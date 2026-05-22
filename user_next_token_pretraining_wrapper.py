# Interesting variables not controlled here:
#
# population size, [catalog.json]
# Gaussian noise, [pipeline.py]
# the future projection horizon? (I don't think this is used in training?),
# details of group mixing patterns [catalog.json],
# prop. and const. vaccination rate [catalog.json],
# quarantine (release) rate [catalog.json].

variable_config = {
    # "synthetic_min_compartments": ,
    # "synthetic_max_compartments": ,

    # "synthetic_min_transitions": ,
    # "synthetic_max_transitions": ,

    # Simulation length
    "synthetic_min_weeks": 210,  # 208.5 would be one year; rounded up
    "synthetic_max_weeks": 210,

    "synthetic_group_ratio": 1.,
    "seasonal_forcing_ratio": 0.333,
    "time_resolution": "daily",
    "daily_ratio": 1.,
    "use_seasonal_forcing": True,
    # "compartments": ,  # Default: All
    # "token_size": ,


    # Training mechanics
    "synthetic_num_train": 20000,
    "synthetic_num_valid": 1000,
    "synthetic_num_test": 1000,
}

deterministic_config = {
    "pretrain_path": "checkpoints/next_token_pretrain_v5_user",
    "use_synthetic_data": "True",
    "file_path": "user_data/combined.pt",
    "finetune_path": "checkpoints/next_token_pretrain_v5_user_with_simul"
}

remaining_defaults = {
    "exp": "next_token_pretrain_v5",
    "use_compartmental": "True",
    "compute_R_t": "True",
    "synthetic_streaming": True,
    "synthetic_use_groups": True,
    "seasonal_forcing_ratio": 0.5,
    "epochs": 159,
    "batch_size": 16, # 64
    "learning_rate": 1e-4,
    "weight_decay": 1e-3,
    "mae_loss_weight": 0,
    "hidden_size": 512,  # 512
    "layers": 4,
    "token_size": 4,
    "patch_encoder_type": "transformer",
    "eval_interval": 100,
    "synthetic_seed": 42,
    "device": "cuda"
}

full_config = {}
full_config.update(variable_config)
full_config.update(deterministic_config)
full_config.update(remaining_defaults)

def __main__():
    # Parse args
    print(" ".join(
        "--" + key + " " + str(val)
        for (key, val)
        in full_config.items()
    ))

if __name__ == "__main__":
    __main__()