import tensorflow as tf
from keras import layers, models
from keras.preprocessing.image import ImageDataGenerator
import os

# Model configuration
IMG_HEIGHT = 128
IMG_WIDTH = 128
BATCH_SIZE = 32
EPOCHS = 10

def create_model():
    model = models.Sequential([
        # Input layer
        layers.Conv2D(32, 3, padding='same', activation='relu', input_shape=(IMG_HEIGHT, IMG_WIDTH, 3)),
        layers.MaxPooling2D(),
        
        # Hidden layers
        layers.Conv2D(64, 3, padding='same', activation='relu'),
        layers.MaxPooling2D(),
        layers.Conv2D(64, 3, padding='same', activation='relu'),
        layers.MaxPooling2D(),
        
        # Dense layers
        layers.Flatten(),
        layers.Dense(64, activation='relu'),
        layers.Dropout(0.5),
        layers.Dense(1, activation='sigmoid')  # Binary classification (real/fake)
    ])
    
    return model

def train_model(train_dir):
    # Data augmentation for training
    train_datagen = ImageDataGenerator(
        rescale=1./255,
        rotation_range=20,
        width_shift_range=0.2,
        height_shift_range=0.2,
        horizontal_flip=True,
        validation_split=0.2
    )

    # Training dataset
    train_generator = train_datagen.flow_from_directory(
        train_dir,
        target_size=(IMG_HEIGHT, IMG_WIDTH),
        batch_size=BATCH_SIZE,
        class_mode='binary',
        subset='training'
    )

    # Validation dataset
    validation_generator = train_datagen.flow_from_directory(
        train_dir,
        target_size=(IMG_HEIGHT, IMG_WIDTH),
        batch_size=BATCH_SIZE,
        class_mode='binary',
        subset='validation'
    )

    # Create and compile model
    model = create_model()
    model.compile(
        optimizer='adam',
        loss='binary_crossentropy',
        metrics=['accuracy']
    )

    # Train the model
    history = model.fit(
        train_generator,
        epochs=EPOCHS,
        validation_data=validation_generator
    )

    # Save the model
    model.save('model/deepfake_model.h5')
    return model, history

if __name__ == "__main__":
    # Check if dataset directory exists
    dataset_dir = "dataset"
    if not os.path.exists(dataset_dir):
        print(f"Please create a '{dataset_dir}' directory with the following structure:")
        print(f"{dataset_dir}/")
        print("├── real/")
        print("│   ├── [real_images...]")
        print("└── fake/")
        print("    ├── [fake_images...]")
        exit(1)

    # Train the model
    model, history = train_model(dataset_dir)
    print("Model training completed and saved as 'model/deepfake_model.h5'")