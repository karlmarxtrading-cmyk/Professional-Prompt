---
license: cc-by-4.0
dataset_info:
- config_name: image_edition
  features:
  - name: source_prompt
    dtype: string
  - name: target_prompt
    dtype: string
  - name: instruct_prompt
    dtype: string
  - name: source_image
    dtype: image
  - name: left_model
    dtype: string
  - name: left_output_image
    dtype: image
  - name: right_model
    dtype: string
  - name: right_output_image
    dtype: image
  - name: vote_type
    dtype: string
  splits:
  - name: test
    num_bytes: 115273640.0
    num_examples: 983
  - name: test_v1
    num_bytes: 107838296.0
    num_examples: 919
  download_size: 201543217
  dataset_size: 223111936.0
- config_name: image_generation
  features:
  - name: prompt
    dtype: string
  - name: left_model
    dtype: string
  - name: left_image
    dtype: image
  - name: right_model
    dtype: string
  - name: right_image
    dtype: image
  - name: vote_type
    dtype: string
  splits:
  - name: test
    num_bytes: 422785238.08
    num_examples: 3192
  - name: test_v1
    num_bytes: 242505052.0
    num_examples: 1735
  download_size: 634234038
  dataset_size: 665290290.0799999
- config_name: video_generation
  features:
  - name: prompt
    dtype: string
  - name: left_model
    dtype: string
  - name: left_video
    dtype: string
  - name: right_model
    dtype: string
  - name: right_video
    dtype: string
  - name: vote_type
    dtype: string
  splits:
  - name: test
    num_bytes: 620884
    num_examples: 1911
  - name: test_v1
    num_bytes: 345647
    num_examples: 1069
  download_size: 277795
  dataset_size: 966531
configs:
- config_name: image_edition
  data_files:
  - split: test
    path: image_edition/test-*
  - split: test_v1
    path: image_edition/test_v1-*
- config_name: image_generation
  data_files:
  - split: test
    path: image_generation/test-*
  - split: test_v1
    path: image_generation/test_v1-*
- config_name: video_generation
  data_files:
  - split: test
    path: video_generation/test-*
  - split: test_v1
    path: video_generation/test_v1-*
---

# GenAI-Bench
[Paper](https://arxiv.org/abs/2406.04485) |
[🤗 GenAI Arena](https://huggingface.co/spaces/TIGER-Lab/GenAI-Arena) |
[Github](https://github.com/TIGER-AI-Lab/GenAI-Bench)
## Introduction
GenAI-Bench is a benchmark designed to benchmark MLLMs’s ability in judging the quality of AI generative contents by comparing with human preferences collected through our [🤗 GenAI-Arnea](https://huggingface.co/spaces/TIGER-Lab/GenAI-Arena). In other words, we are evaluting the capabilities of existing MLLMs as a multimodal reward model, and in this view, GenAI-Bench is a reward-bench for multimodal generative models.

We filter existing votes collecte visa NSFW filter and other heuristics, and then finally resulting in 1735 votes for image generation, 919 votes for image editing, and 1069 votes for video generation, which is used to evaluate the performance of MLLMs on aligning with human preferences. 

We adopts a pairwise comparison template for each tasks, where the model is asked to output 4 labels for each pair of AI generative contents, which are `A>B`, `B>A`, `A=B=Good`, `A=B=Bad`. We then calculate the average accuracy of the model by comparing the model's prediction with the human preference. 

The prompt templates are shown below:
- [Image Generation](https://github.com/TIGER-AI-Lab/GenAI-Bench/blob/main/genaibench/templates/image_generation/pairwise.txt) 
- [Image Editing](https://github.com/TIGER-AI-Lab/GenAI-Bench/blob/main/genaibench/templates/image_edition/pairwise.txt) 
- [Video Generation](https://github.com/TIGER-AI-Lab/GenAI-Bench/blob/main/genaibench/templates/video_generation/pairwise.txt) 

## Evaluate a new model
Please refer to our Github READMD: [#evaluate-a-model](https://github.com/TIGER-AI-Lab/GenAI-Bench?tab=readme-ov-file#evaluate-a-model)

## Contribute a new model
Please refer to our Github READMD: [#contributing-a-new-model](https://github.com/TIGER-AI-Lab/GenAI-Bench?tab=readme-ov-file#contributing-a-new-model)

## Current Leaderboard (on `test_v1` split)
(Updated on 2024-08-09)
|          Model          | Template | Image Generation | Image Editing | Video Generation | Average |
| :---------------------: | :------: | :--------------: | :-----------: | :--------------: | :-----: |
|          random         | pairwise |      25.36       |      25.9     |      25.16       |  25.47  |
|          gpt4o          | pairwise |      45.59       |     53.54     |      48.46       |   49.2  |
|      gemini-1.5-pro     | pairwise |      44.67       |     55.93     |      46.21       |  48.94  |
|          llava          | pairwise |       37.0       |     26.12     |       30.4       |  31.17  |
|         idefics2        | pairwise |      42.25       |     27.31     |      16.46       |  28.67  |
|        llavanext        | pairwise |      22.65       |     25.35     |       21.7       |  23.23  |
|      minicpm-V-2.5      | pairwise |      37.81       |     25.24     |       6.55       |   23.2  |
|          blip2          | pairwise |      26.34       |     26.01     |      16.93       |  23.09  |
|        videollava       | pairwise |      37.75       |     26.66     |       0.0        |  21.47  |
|          cogvlm         | pairwise |      29.34       |      0.0      |       24.6       |  17.98  |
|          qwenVL         | pairwise |      26.63       |     14.91     |       2.15       |  14.56  |
|       instructblip      | pairwise |       3.11       |      19.8     |       3.74       |   8.88  |
|         idefics1        | pairwise |       0.81       |      5.66     |       0.19       |   2.22  |
|        ottervideo       | pairwise |       0.0        |      0.0      |       0.0        |   0.0   |
|        otterimage       | pairwise |       0.0        |      0.0      |       0.0        |   0.0   |
|         kosmos2         | pairwise |       0.0        |      0.0      |       0.0        |   0.0   |

## Citation
```bibtex
@article{jiang2024genai,
  title={GenAI Arena: An Open Evaluation Platform for Generative Models},
  author={Jiang, Dongfu and Ku, Max and Li, Tianle and Ni, Yuansheng and Sun, Shizhuo and Fan, Rongqi and Chen, Wenhu},
  journal={arXiv preprint arXiv:2406.04485},
  year={2024}
}
```