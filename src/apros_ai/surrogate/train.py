from apros_ai.surrogate_train import train_surrogate

if __name__ == '__main__':
    cfg = {'data_csv':'surrogate/data/train.csv','out_model':'surrogate/models/surrogate.pt','epochs':5}
    train_surrogate(cfg)
