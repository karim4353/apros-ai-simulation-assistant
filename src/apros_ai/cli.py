import argparse
from apros_ai.surrogate_train import train_surrogate
from apros_ai.optimizer.bayes_opt_wrapper import run_optimization

def main():
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest='cmd')
    t = sub.add_parser('train-surrogate')
    t.add_argument('--config', default='surrogate/configs/example.yaml')
    r = sub.add_parser('run-optimization')
    r.add_argument('--config', default='experiments/configs/opt_example.yaml')
    e = sub.add_parser('evaluate')
    e.add_argument('--run', default='experiments/results')
    args = parser.parse_args()
    if args.cmd == 'train-surrogate':
        train_surrogate({'data_csv':'surrogate/data/train.csv','out_model':'surrogate/models/surrogate.pt','epochs':5})
    elif args.cmd == 'run-optimization':
        res = run_optimization({'n_calls':20})
        print(res)
    elif args.cmd == 'evaluate':
        print('Evaluation placeholder: inspect experiments/results')
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
