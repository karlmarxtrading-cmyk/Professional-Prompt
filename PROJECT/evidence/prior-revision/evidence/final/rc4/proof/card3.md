---
license: apache-2.0
task_categories:
- question-answering
language:
- en
size_categories:
- 10K<n<100K
---
[📃Paper](https://www.arxiv.org/abs/2509.22799) | 
[🌐Website](https://tiger-ai-lab.github.io/VideoScore2/) | 
[💻Code](https://github.com/TIGER-AI-Lab/VideoScore2) | 
[🛢️Dataset (VideoFeedback2)](https://huggingface.co/datasets/TIGER-Lab/VideoFeedback2) | 
[🤗Model (VideoScore2)](https://huggingface.co/TIGER-Lab/VideoScore2) |
[🤗Space (VideoScore2)](https://huggingface.co/spaces/TIGER-Lab/VideoScore2) |
[🤗50K videos cache](https://huggingface.co/datasets/hexuan21/VideoScore2_video_cache)

## Overview
VideoFeedback2 is a large-scale, human-annotated dataset designed for training and evaluating multi-dimensional video evaluator [🤗Model (VideoScore2)](https://huggingface.co/TIGER-Lab/VideoScore2). It contains 27,168 AI-generated videos paired with **fine-grained human feedback scores** and **reasoning traces** across three evaluation dimensions: 
(1) Visual Quality; (2) Text Alignment; (3) Physical/Common-sense consistency.

Prompt Collection: 2,933 unique text-to-video prompts sourced from both VidProM and Koala-36M datasets, supplemented with manually curated prompts emphasizing multi-action, OCR-text, and camera motion scenarios.
Prompts underwent rule-based and LLM-based filtering to remove incoherent or underspecified cases.

Video Collection: Videos were collected from 22 text-to-video (T2V) models, including diffusion-based and transformer-based systems such as ModelScope, VideoCrafter2, StepVideo-T2V, and Kling-1.6.
Each prompt was rendered by 10 randomly selected models spanning four quality tiers (Poor → Modern), producing a balanced distribution of resolutions (256×256–1980×982), frame rates (8–30 fps), and durations (1–6 s).

Annotation and Post-processing: please refer to our [paper](https://www.arxiv.org/abs/2509.22799) (Section3 and Appendix A) for more details.

For training, see [VideoScore2/training](https://github.com/TIGER-AI-Lab/VideoScore2/tree/main/training) for details.
.
For evaluation, see [VideoScore2/evaluation](https://github.com/TIGER-AI-Lab/VideoScore2/tree/main/eval) for details

## Citation
```bibtex
@misc{he2025videoscore2thinkscoregenerative,
      title={VideoScore2: Think before You Score in Generative Video Evaluation}, 
      author={Xuan He and Dongfu Jiang and Ping Nie and Minghao Liu and Zhengxuan Jiang and Mingyi Su and Wentao Ma and Junru Lin and Chun Ye and Yi Lu and Keming Wu and Benjamin Schneider and Quy Duc Do and Zhuofeng Li and Yiming Jia and Yuxuan Zhang and Guo Cheng and Haozhe Wang and Wangchunshu Zhou and Qunshu Lin and Yuanxing Zhang and Ge Zhang and Wenhao Huang and Wenhu Chen},
      year={2025},
      eprint={2509.22799},
      archivePrefix={arXiv},
      primaryClass={cs.CV},
      url={https://arxiv.org/abs/2509.22799}, 
}
```