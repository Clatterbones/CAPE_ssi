This is a set of exploratory tweaks and wrappers on the original [repo](https://github.com/nuuuh/CAPE) of [CAPE](https://arxiv.org/abs/2502.03393). All credit for the base code to the authors. You can find the original readme in ORIG_README.md. Requirements remain the same. The goal of this exploration is a first-impression of how well the model performs on extensive Danish data (i.e. with richer demographic annotations and higher frequency). In particular, the model is finetuned and evaluated on Danish COVID-19 case counts. It was also subjected to a new batch of simulated finetuning for the model head where simulation variables are based on heuristic values that match the Danish context.

<u>Note that this exploration has been performed on, and is adjusted to, a Windows OS.</u> This should only concern a few script calls and text encoding options. Note that PyTorch needs to be explicitly installed with CUDA on Windows.

## New files added to the file tree

```
├── epirecipe/
│   ├── user_catalog.json  # Custom simulation parameters
├── src/
│   ├── user_run_online_comparison.sh  # Evaluation script customized to match the paper values (diff. window splitting values) and to include COVID data
│   ├── user_run_second_stage_pretrain  # Second stage pretraining with updated input directory paths
│   └── additions/
│       ├── covid_data_processing.ipynb  # Exploratory notebook with inspection and processing of COVID data so it matches the TYCHO schema
│       └── user_data_inspector.ipynb  #  Exploration of the data formatting in the original project
├── user_data/  # Data .pt files formatted as the original project TYCHO file, but using various mutations on the COVID data (see src/covid_data_preprocessing.ipynb and src/user_data_inspector.ipynb)
├── user_next_token_pretraining_wrapper.py  # Set of dicts with tweaked and default pretraining command line arguments and a very primitive writer to CLI format
├── user_next_token_pretraining.py  # A copy of next_token_pretraining.py that, instead of training from scratch, loads the pretrained model and proceeds with simulated data in finetuning mode
└── user_run_pretrain.ps1  # A tiny PowerShell script for storing the variables given in user_next_token_pretraining_wrapper.py and passing them to user_next_token_pretraining.py
```


## Partial list of other tweaks

- `run_online_comparison_user.sh` contains custom data paths. I've also changed the default values for `num_folds` and `base_train_rate`.
- In `strategy_online.py`, I've changed the validation window (`valid_start`) to match the 20% reported in the paper rather than the default.
- A custom CATALOG_PATH has been added to `pipeline.py`, and custom mixing matrices are added to `pipeline.generate_mixing_matrix`.
- `web_server.py` and `web_interface_enhanced.html` have been fixed to properly display sliding values and expanded to allow more extreme variables and my custom mixing matrices.