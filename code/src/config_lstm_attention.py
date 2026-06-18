# LSTM-Attention 模型配置
sequence_length = 60
feature_num = '158+39'

config = {
    'sequence_length': sequence_length,
    'd_model': 256,
    'nhead': 4,
    'num_layers': 3,
    'dim_feedforward': 512,
    'batch_size': 4,
    'num_epochs': 60,
    'learning_rate': 5e-6,
    'dropout': 0.1,
    'feature_num': feature_num,
    'max_grad_norm': 5.0,

    # 损失函数权重
    'pairwise_weight': 1.5,
    'base_weight': 1.0,
    'top5_weight': 3.0,  # 提高top5权重

    # 模型类型: 'transformer' 或 'lstm_attention'
    'model_type': 'lstm_attention',

    'output_dir': f'./model/{sequence_length}_{feature_num}_lstm_att',
    'data_path': './data',
}
