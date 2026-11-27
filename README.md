# Plant Disease Detection from Leaf Images

A college mini project that classifies **Apple** and **Tomato** leaf images with a PyTorch EfficientNet-B0 model and displays the prediction in a Flask web application.

## Supported classes

| Plant | Classes |
| --- | --- |
| Apple | Apple Scab, Black Rot, Cedar Apple Rust, Healthy |
| Tomato | Bacterial Spot, Early Blight, Late Blight, Leaf Mold, Septoria Leaf Spot, Spider Mites, Target Spot, Yellow Leaf Curl Virus, Mosaic Virus, Healthy |

## Measured evaluation result

The included model was trained on the Apple and Tomato classes in the PlantVillage dataset and evaluated on its separate official test split.

| Metric | Result |
| --- | ---: |
| Test images | 4,250 |
| Test accuracy | **98.94%** |
| Macro F1 score | **98.90%** |

This score applies to PlantVillage-style leaf photographs. Field photos with poor focus, shadows, soil backgrounds, or multiple leaves can produce lower confidence and accuracy.

## Run the website

```zsh
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
cd web_app
../.venv/bin/python app.py
```

Open [http://127.0.0.1:5000](http://127.0.0.1:5000), upload a clear Apple or Tomato leaf image, and select **Predict Disease**.

## Project files

```text
Plant-Disease-Detection-Using-Leaf-Images-/
├── best_model.pth                    # Trained EfficientNet-B0 weights
├── class_names.json                  # The 14 model labels
├── training.py                       # Reproducible training and evaluation script
├── download_apple_tomato_dataset.sh  # Downloads only Apple and Tomato data locally
├── requirements.txt                  # Python dependencies
└── web_app/
    ├── app.py                        # Flask application
    ├── index.html                    # Single-page user interface
    ├── main.js                       # Upload and prediction request logic
    ├── style.css                     # User interface styling
    └── utils/model_utils.py          # Model loading and inference
```

`best_model.pth` is required for predictions. It contains learned numeric weights, while `training.py` and `web_app/utils/model_utils.py` contain the model architecture, training, and inference code.

## Reproduce training

The following command downloads PlantVillage images into the local `Test/` directory. The data is intentionally excluded from Git because it is large.

```zsh
bash download_apple_tomato_dataset.sh
```

Train and evaluate the model:

```zsh
.venv/bin/python training.py --epochs 10 --batch-size 64 --min-test-accuracy 95
```

The training script writes `metrics.json` and `confusion_matrix.csv` locally. It exits with a non-zero status if the measured official test accuracy is below 95%.

## Technology

- Python, PyTorch, Torchvision
- EfficientNet-B0 transfer learning
- Flask
- HTML, CSS, and JavaScript
- Pillow image processing
