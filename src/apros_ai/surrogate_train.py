import torch, os
import numpy as np, pandas as pd
from .surrogate_model import MLPSurrogate
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error

def train_surrogate(config):
    data_csv = config.get('data_csv','surrogate/data/train.csv')
    out_model = config.get('out_model','surrogate/models/surrogate.pt')
    epochs = int(config.get('epochs', 10))
    df = pd.read_csv(data_csv)
    X = df[['gain','tau','freq','damping']].values.astype(float)
    y_cols = [c for c in df.columns if c.startswith('y_')]
    Y = df[y_cols].values.astype(float)
    X_train, X_val, Y_train, Y_val = train_test_split(X,Y,test_size=0.2,random_state=0)
    device = 'cuda' if torch.cuda.is_available() else 'cpu'
    model = MLPSurrogate(X.shape[1], Y.shape[1], hidden=64).to(device)
    opt = torch.optim.Adam(model.parameters(), lr=1e-3)
    for ep in range(epochs):
        model.train()
        xb = torch.tensor(X_train, dtype=torch.float32, device=device)
        yb = torch.tensor(Y_train, dtype=torch.float32, device=device)
        pred = model(xb)
        loss = ((pred - yb)**2).mean()
        opt.zero_grad(); loss.backward(); opt.step()
        if ep % 5 == 0:
            model.eval()
            with torch.no_grad():
                vpred = model(torch.tensor(X_val, dtype=torch.float32, device=device)).cpu().numpy()
            mae = mean_absolute_error(Y_val, vpred)
            rmse = mean_squared_error(Y_val, vpred, squared=False)
            print(f'Epoch {ep} loss={loss.item():.4f} val_mae={mae:.4f} val_rmse={rmse:.4f}')
    os.makedirs(os.path.dirname(out_model), exist_ok=True)
    torch.save(model.state_dict(), out_model)
    return out_model
