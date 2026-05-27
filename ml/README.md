# ML Model Notice

`model.pkl` is not included in this repository because the file size exceeds GitHub's upload limit (737MB).

To generate the model locally, run:

```bash
python ml/train_model.py
```

This will:
- Train the Random Forest intrusion detection model
- Use `network_dataset.csv` as the training dataset
- Generate `model.pkl` inside the `ml/` folder

## Requirements

- scikit-learn
- pandas
- numpy
- joblib

Install dependencies using:

```bash
pip install -r requirements.txt
```
