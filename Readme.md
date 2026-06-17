# Sign Language Detection using TensorFlow Object Detection

A machine learning project for detecting hand gestures and sign language using TensorFlow's Object Detection API with SSD MobileNet architecture.

## Overview

This project implements a real-time sign language recognition system trained on custom gesture datasets. It uses transfer learning with pre-trained SSD MobileNet v2 models for efficient gesture detection.

**Supported Gestures:**
- Hello
- I Love You
- Thanks
- Yes

## Project Structure

```
├── capture_images.py          # Script to capture training images
├── dataset/                   # Training and validation image data
│   ├── hello/
│   ├── I_Love_You/
│   ├── thanks/
│   └── Yes/
├── labels.csv                 # Annotation labels (CSV format)
├── requirements.txt           # Python dependencies
├── saved_model.pb            # Exported trained model
├── Tensorflow/
│   ├── models/               # TensorFlow Object Detection API
│   └── workspace/
│       ├── training_demo/
│       ├── annotations/
│       ├── pre-trained-models/
│       └── exported-models/
└── protoc/                    # Protocol Buffer compiler
```

## Requirements

- Python 3.9+
- TensorFlow 2.13.1
- CUDA 11.8 (optional, for GPU support)
- 8GB+ RAM (16GB+ recommended for training)

## Installation

### 1. Create Virtual Environment

```bash
# Windows
py -m venv .venv
.\.venv\Scripts\activate

# Linux/Mac
python3 -m venv .venv
source .venv/bin/activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Setup TensorFlow Object Detection

```bash
cd Tensorflow/models/research
protoc object_detection/protos/*.proto --python_out=.
copy object_detection\packages\tf2\setup.py .
python -m pip install .
cd ../../..
```

## Usage

### Capturing Training Data

To capture images for a new gesture:

```bash
python capture_images.py
```

Edit the gesture name in the script:
```python
gesture_name = "hello"  # Change to your gesture name
```

**Tips for better results:**
- Capture 200-300 images per gesture
- Use varied backgrounds, lighting, and hand positions
- Include different angles and distances
- Split roughly 80% training, 20% validation (e.g., 240 training, 60 validation)

### Training the Model

1. **Update pipeline configuration** in `Tensorflow/workspace/training_demo/models/ssd_mobilenet_v2_fpnlite_320x320_coco17_tpu-8/pipeline.config`:

```ini
# Update paths
train_input_reader {
    label_map_path: "annotations/label_map.pbtxt"
    tf_record_input_reader {
        input_path: "annotations/train.record"
    }
}

eval_input_reader {
    label_map_path: "annotations/label_map.pbtxt"
    tf_record_input_reader {
        input_path: "annotations/test.record"
    }
}

# Set number of classes
model {
    ssd {
        num_classes: 4  # Change based on your gestures
    }
}

# Pretrained model checkpoint
fine_tune_checkpoint: "pre-trained-models/ssd_mobilenet_v2_fpnlite_320x320_coco17_tpu-8/checkpoint/ckpt-0"
fine_tune_checkpoint_type: "detection"
```

2. **Start training**:

```bash
cd Tensorflow/models/research
python -m object_detection.model_main_tf2 ^
  --pipeline_config_path="..\workspace\training_demo\models\ssd_mobilenet_v2_fpnlite_320x320_coco17_tpu-8\pipeline.config" ^
  --model_dir="..\workspace\training_demo\models\my_ssd_training" ^
  --num_train_steps=2000 ^
  --alsologtostderr
```

3. **Export trained model**:

```bash
python -m object_detection.exporter_main_v2 ^
  --input_type=image_tensor ^
  --pipeline_config_path="..\workspace\training_demo\models\ssd_mobilenet_v2_fpnlite_320x320_coco17_tpu-8\pipeline.config" ^
  --trained_checkpoint_dir="..\workspace\training_demo\models\my_ssd_training" ^
  --output_directory="..\workspace\training_demo\exported-models\my_model"
```

### Running Inference

```bash
cd Tensorflow/models/research
python -m object_detection.sign_detection_saved_model
```

### Evaluate Model Accuracy

```bash
cd Tensorflow/models/research
python -m object_detection.model_main_tf2 ^
  --pipeline_config_path="..\workspace\training_demo\models\ssd_mobilenet_v2_fpnlite_320x320_coco17_tpu-8\pipeline.config" ^
  --model_dir="..\workspace\training_demo\models\my_ssd_training" ^
  --checkpoint_dir="..\workspace\training_demo\models\my_ssd_training" ^
  --alsologtostderr
```

## Dataset

The dataset consists of XML annotation files organized by gesture class:
- **hello/**: 47 annotated images
- **I_Love_You/**: 50 annotated images
- **thanks/**: Training data
- **Yes/**: Training data

### Recommended Dataset Size
- **Training**: 240-300 images per gesture (4 gestures = 960-1200 images)
- **Validation**: 60 images per gesture (4 gestures = 240 images)

## Model Architecture

- **Base Model**: SSD MobileNet v2 FPNLite 320x320
- **Framework**: TensorFlow 2.13.1
- **Input Size**: 320x320 pixels
- **Backbone**: MobileNetV2 (lightweight, suitable for real-time inference)

## Performance Tips

- Use GPU acceleration for faster training (CUDA 11.8+)
- Augment data with rotation, brightness, and contrast variations
- Monitor training loss on TensorBoard
- Early stopping if validation loss plateaus

## Troubleshooting

**Issue**: CUDA not found
- Install NVIDIA GPU drivers and CUDA 11.8
- Reinstall TensorFlow: `pip install --upgrade tensorflow[and-cuda]`

**Issue**: Model not loading
- Ensure exported-models directory is correct
- Verify saved_model.pb exists in output directory

**Issue**: Low accuracy
- Collect more diverse training data
- Increase number of training steps
- Apply data augmentation

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for contribution guidelines.

## License

This project is licensed under the MIT License - see [LICENSE](LICENSE) file for details.

## References

- [TensorFlow Object Detection API](https://github.com/tensorflow/models/tree/master/research/object_detection)
- [SSD MobileNet Architecture](https://github.com/tensorflow/models/tree/master/research/object_detection/g3doc/tf2_detection_zoo.md)
- [COCO Dataset Format](https://cocodataset.org/)

## Support

For issues or questions, please open an issue on GitHub.
