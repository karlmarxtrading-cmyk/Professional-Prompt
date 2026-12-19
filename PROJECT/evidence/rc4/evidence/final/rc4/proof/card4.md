---
language:
- en
license: apache-2.0
size_categories:
- 10K<n<100K
task_categories:
- video-classification
pretty_name: VideoFeedback
tags:
- video
dataset_info:
- config_name: annotated
  features:
  - name: id
    dtype: string
  - name: images
    sequence: string
  - name: text prompt
    dtype: string
  - name: video link
    dtype: string
  - name: visual quality
    dtype: int64
  - name: temporal consistency
    dtype: int64
  - name: dynamic degree
    dtype: int64
  - name: text-to-video alignment
    dtype: int64
  - name: factual consistency
    dtype: int64
  - name: conversations
    list:
    - name: from
      dtype: string
    - name: value
      dtype: string
  splits:
  - name: test
    num_bytes: 1348268
    num_examples: 680
  - name: train
    num_bytes: 65281005
    num_examples: 32901
  download_size: 45128599
  dataset_size: 66629273
- config_name: real
  features:
  - name: id
    dtype: string
  - name: images
    sequence: string
  - name: text prompt
    dtype: string
  - name: video link
    dtype: string
  - name: visual quality
    dtype: int64
  - name: temporal consistency
    dtype: int64
  - name: dynamic degree
    dtype: int64
  - name: text-to-video alignment
    dtype: int64
  - name: factual consistency
    dtype: int64
  - name: conversations
    list:
    - name: from
      dtype: string
    - name: value
      dtype: string
  splits:
  - name: train
    num_bytes: 8072782
    num_examples: 4000
  - name: test
    num_bytes: 162240
    num_examples: 80
  download_size: 3963450
  dataset_size: 8235022
configs:
- config_name: annotated
  data_files:
  - split: train
    path: annotated/train-*
  - split: test
    path: annotated/test-*
- config_name: real
  data_files:
  - split: test
    path: real/test-*
  - split: train
    path: real/train-*
---
[📃Paper](https://arxiv.org/abs/2406.15252) | [🌐Website](https://tiger-ai-lab.github.io/VideoScore/) | [💻Github](https://github.com/TIGER-AI-Lab/VideoScore) | [🛢️Datasets](https://huggingface.co/datasets/TIGER-Lab/VideoFeedback) | [🤗Model](https://huggingface.co/TIGER-Lab/VideoScore) | [🤗Demo](https://huggingface.co/spaces/TIGER-Lab/VideoScore)


## Overview
VideoFeedback contains a total of 37.6K text-to-video pairs from 11 popular video generative models, 
with some real-world videos as data augmentation. 
The videos are annotated by raters for five evaluation dimensions: 
Visual Quality, Temporal Consistency, Dynamic Degree, 
Text-to-Video Alignment and Factual Consistency, in 1-4 scoring scale. 
VideoFeedback is used to for trainging of [VideoScore](https://huggingface.co/TIGER-Lab/VideoScore)

Below we show the detailed description of our VideoFeedback dataset. 
![Dataset Statistics](https://tiger-ai-lab.github.io/VideoScore/static/images/dataset.png)

## Load Dataset
- Load certain split and certain config of dataset 
```python
from datasets import load_dataset
dataset=load_dataset("TIGER-Lab/Video_feedback",name="annotated",split="test")
print(dataset[0].keys())
print(dataset[0]["id"])
"""
dict_keys(['id', 'images', 'text prompt', 'video link', 'visual quality', 'temporal consistency', 'dynamic degree', 'text-to-video alignment', 'factual consistency', 'conversations'])
7001917
"""
```

- Load all subsets/configs of certain split
```python
from datasets import get_dataset_config_names, load_dataset
for config_name in get_dataset_config_names("TIGER-Lab/VideoFeedback"):
    test_data = load_dataset("TIGER-Lab/VideoFeedback", name=config_name, split="test")
    print(test_data[0]["id"])
"""
7001917
p006515
"""
```


## Citation
```bibtex
@article{he2024videoscore,
  title = {VideoScore: Building Automatic Metrics to Simulate Fine-grained Human Feedback for Video Generation},
  author = {He, Xuan and Jiang, Dongfu and Zhang, Ge and Ku, Max and Soni, Achint and Siu, Sherman and Chen, Haonan and Chandra, Abhranil and Jiang, Ziyan and Arulraj, Aaran and Wang, Kai and Do, Quy Duc and Ni, Yuansheng and Lyu, Bohan and Narsupalli, Yaswanth and Fan, Rongqi and Lyu, Zhiheng and Lin, Yuchen and Chen, Wenhu},
  journal = {ArXiv},
  year = {2024},
  volume={abs/2406.15252},
  url = {https://arxiv.org/abs/2406.15252},
}
```
