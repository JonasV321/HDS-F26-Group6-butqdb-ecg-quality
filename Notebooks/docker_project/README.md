# ECG Quality Classification — Docker Evaluation

## Build and run commands
```bash
cd Notebooks/docker_project
docker build -t semester-project .
docker run --rm semester-project
```

## Expected output
```text
Confusion Matrix on held-out test set:
                  Predicted 0  Predicted 1
Actual 0 (Clean)          112            0
Actual 1 (Noisy)           14           54
```
