import os, json
from pathlib import Path
import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers

ROOT=Path(__file__).parent
DATA=ROOT/"data"/"RealWaste"
OUT=ROOT/"models"
IMG_SIZE=(224,224)
BATCH=32
SEED=42
if not DATA.exists():
    raise SystemExit(f"Dataset folder not found: {DATA}")
train_ds=keras.utils.image_dataset_from_directory(DATA,validation_split=0.2,subset="training",seed=SEED,image_size=IMG_SIZE,batch_size=BATCH)
val_ds=keras.utils.image_dataset_from_directory(DATA,validation_split=0.2,subset="validation",seed=SEED,image_size=IMG_SIZE,batch_size=BATCH)
classes=train_ds.class_names
expected={"Cardboard","Food Organics","Glass","Metal","Miscellaneous Trash","Paper","Plastic","Textile Trash","Vegetation"}
if set(classes)!=expected:
    raise SystemExit("Folder classes must exactly match the 9 RealWaste class names. Found: "+", ".join(classes))
AUTOTUNE=tf.data.AUTOTUNE
train_ds=train_ds.cache().shuffle(1000).prefetch(AUTOTUNE)
val_ds=val_ds.cache().prefetch(AUTOTUNE)
augment=keras.Sequential([layers.RandomFlip("horizontal"),layers.RandomRotation(0.08),layers.RandomZoom(0.12)])
base=keras.applications.MobileNetV2(input_shape=IMG_SIZE+(3,),include_top=False,weights="imagenet")
base.trainable=False
inputs=keras.Input(shape=IMG_SIZE+(3,))
x=augment(inputs)
x=keras.applications.mobilenet_v2.preprocess_input(x)
x=base(x,training=False)
x=layers.GlobalAveragePooling2D()(x)
x=layers.Dropout(0.25)(x)
outputs=layers.Dense(len(classes),activation="softmax")(x)
model=keras.Model(inputs,outputs)
model.compile(optimizer=keras.optimizers.Adam(1e-3),loss="sparse_categorical_crossentropy",metrics=["accuracy"])
callbacks=[keras.callbacks.EarlyStopping(patience=4,restore_best_weights=True),keras.callbacks.ModelCheckpoint(OUT/"greensort.keras",save_best_only=True)]
OUT.mkdir(parents=True,exist_ok=True)
model.fit(train_ds,validation_data=val_ds,epochs=15,callbacks=callbacks)
# Fine-tune the last layers at a low learning rate.
base.trainable=True
for layer in base.layers[:-30]: layer.trainable=False
model.compile(optimizer=keras.optimizers.Adam(1e-5),loss="sparse_categorical_crossentropy",metrics=["accuracy"])
model.fit(train_ds,validation_data=val_ds,epochs=8,callbacks=callbacks)
model.save(OUT/"greensort.keras")
(OUT/"class_names.json").write_text(json.dumps(classes,ensure_ascii=False,indent=2),encoding="utf-8")
print("Saved model:",OUT/"greensort.keras")
