<h1 align="center">
  <strong>Closing Information Gaps in Autonomous Driving</strong>
</h1>

<h3 align="center">A Survey of Collaborative Perception, Prediction, and Planning</h3>

<p align="center">
  Kang Yang<sup>1</sup> &nbsp;·&nbsp; Yuxuan Liu<sup>2</sup> &nbsp;·&nbsp; Tianci Bu<sup>3</sup> &nbsp;·&nbsp; Yongcai Wang<sup>1</sup><br>
  <sup>1</sup>Renmin University of China &nbsp;·&nbsp; <sup>2</sup>Xidian University &nbsp;·&nbsp; <sup>3</sup>The Hong Kong University of Science and Technology
</p>

<div align="center">

[![GitHub](https://img.shields.io/badge/GitHub-Awesome--Collaborative--Driving-181717?logo=github)](https://github.com/sidiangongyuan/Awesome-Collaborative-Driving)
![arXiv](https://img.shields.io/badge/arXiv-coming%20soon-b31b1b?logo=arXiv)
[![Papers](https://img.shields.io/badge/Papers-250-6C5CE7)](#paper-list)
[![Datasets and simulators](https://img.shields.io/badge/Datasets%20and%20simulators-99-2E9DE0)](#datasets)
[![GitHub stars](https://img.shields.io/github/stars/sidiangongyuan/Awesome-Collaborative-Driving?style=social)](https://github.com/sidiangongyuan/Awesome-Collaborative-Driving/stargazers)
[![Contributions](https://img.shields.io/badge/Contributions-welcome-brightgreen)](#contributing)
[![License](https://img.shields.io/badge/License-MIT-yellow)](LICENSE)

</div>

## 📢 News

- [2026/12] 🗃️ The repository launches with the works, datasets, benchmarks, and simulators reviewed in the survey.

## 📜 Overview

<div align="center">
  <img src="assets/overview.png" alt="Overview of the survey: four information gaps, the chain from sensing to decision, and the chapters." width="100%" />
  <p><em>Overview of the survey. The axis on the left lists the four information gaps. The box at the bottom holds the chain that shared information follows: sensed, message, send or request, fuse, decide. Each chapter grows from its step of the chain, and each tag is one representative work.</em></p>
</div>

[Introduction](#introduction) | [Information Gaps](#information-gaps) | [Paper List](#paper-list) | [Datasets, Benchmarks, and Simulators](#datasets) | [Related Surveys](#related-surveys) | [Contributing](#contributing) | [Citation](#citation) | [Contact](#contact)

<a name="introduction"></a>
## 👋 Introduction

This repository accompanies the survey **_Closing Information Gaps in Autonomous Driving: A Survey of Collaborative Perception, Prediction, and Planning_**. It lists the 250 works and the 99 datasets, benchmarks, and simulators that the survey reviews, in the order of its chapters.

An autonomous vehicle must often decide before its own sensors can supply what the decision needs: a motorcycle hidden behind a bus, a pedestrian seen as a few points, the motion that led to the present, or the plan of another driver. Other vehicles and roadside units may hold this information. The survey reviews collaborative perception, prediction, and planning in terms of **information gaps**: task-relevant information that the ego vehicle cannot recover from its own sensing and history by the time a decision must be made. A shared message has cooperation value when it closes such a gap before the decision and thereby improves the output.

The survey follows shared information along one chain, in which every message carries the time its content was acquired and a decision uses only the messages that have arrived. Each chapter answers one question:

| Chapter | Question | Works |
|---|---|---:|
| [§3 Interface](#interface) | What is shared? | 41 |
| [§4 Delivery](#delivery) | How is it selected and sent? | 36 |
| [§5 Fusion](#fusion) | Can the receiver use it? | 74 |
| [§6 Decision](#decision) | Does the decision change? | 50 |
| [§7 Generalization](#generalization) | Does what is learned hold in deployment? | 43 |
| [§8 Evidence](#evidence) | How deep does the test go? | 6 |

<a name="information-gaps"></a>
## 🧩 Four Information Gaps

<div align="center">
  <img src="assets/running_example.png" alt="Running example: an unprotected left turn at an occluded intersection." width="85%" />
  <p><em>The running example of the survey: an unprotected left turn at an occluded intersection. The ego vehicle E senses the bus, the van, and a few points on the pedestrian. The roadside unit R senses the motorcycle, the whole pedestrian, and the pedestrian's track. Only the bus knows its plan.</em></p>
</div>

The survey distinguishes four kinds of information gaps by what the ego vehicle lacks at a decision time:

| Tag | Gap | What the ego vehicle lacks | In the running example | Who can close it |
|:---:|---|---|---|---|
| `C` | **Coverage** | The target is not observed at all. | the motorcycle hidden by the bus | a participant with a different viewpoint |
| `F` | **Fidelity** | The target is observed, but too sparsely or too noisily for the task. | the pedestrian half hidden by the van, seen in a few LiDAR points | observations from a closer or complementary sensor |
| `H` | **History** | The past observations or timely updates needed to estimate the current state are missing. | the pedestrian's walk behind the van, which the ego vehicle did not see | a participant that has tracked the target |
| `I` | **Intent** | The needed quantity cannot be observed by any sensor. | whether the bus is about to start its turn | the participant that holds the plan |

The four types are not exclusive: one scene usually contains several gaps, and one message can address more than one of them. Each entry of the paper list carries the tags of the gaps that the work states it addresses or tests in its experiments, as recorded in the survey.

<a name="paper-list"></a>
## 📂 Paper List

**Chapters:** [Interface](#interface) | [Delivery](#delivery) | [Fusion](#fusion) | [Decision](#decision) | [Generalization](#generalization) | [Evidence](#evidence)

Each entry gives the venue and year, the method name and title, the gap tags (`C` coverage, `F` fidelity, `H` history, `I` intent), and links to the paper and the code. A work appears once, under the section that discusses its main contribution. Within a section, newer works come first.

<!-- PAPERS:START -->

<a name="interface"></a>
### 🔌 §3 Interface: What is shared?

<details>
<summary>The families of message media (Figure 4 of the survey).</summary>

<div align="center">
  <img src="assets/interface_overview.png" alt="The families of message media (Figure 4 of the survey)." width="85%" />
</div>

</details>

#### 3.1 Measured data: points and images

- **`CVPR 2026`** **CoLC**: Communication-Efficient Collaborative Perception with LiDAR Completion. `C` `F` [[paper](https://arxiv.org/abs/2603.00682)]
- **`T-ITS 2022`** **Arnold et al.** — Cooperative Perception for 3D Object Detection in Driving Scenarios Using Infrastructure Sensors. `C` `F` [[paper](https://arxiv.org/abs/1912.12147)]
- **`ICDCS 2019`** **Cooper**: Cooperative Perception for Connected Autonomous Vehicles Based on 3D Point Clouds. `C` `F` [[paper](https://arxiv.org/abs/1905.05265)]

#### 3.2.1 Dense feature maps

- **`ICRA 2026`** **EIMC**: Efficient Instance-aware Multi-modal Collaborative Perception. `C` [[paper](https://arxiv.org/abs/2603.02532)] [[code](https://github.com/sidiangongyuan/EIMC)]
- **`ICCV 2025`** **V2XPnP**: Vehicle-to-Everything Spatio-Temporal Fusion for Multi-Agent Perception and Prediction. `C` `H` [[paper](https://arxiv.org/abs/2412.01812)] [[code](https://github.com/Zewei-Zhou/V2XPnP)]
- **`CoRL 2023`** **CoBEVT**: Cooperative Bird's Eye View Semantic Segmentation with Sparse Transformers. `C` `F` [[paper](https://proceedings.mlr.press/v205/xu23a.html)] [[code](https://github.com/DerrickXuNu/CoBEVT)]
- **`CVPR 2023`** **CoCa3D** — Collaboration Helps Camera Overtake LiDAR in 3D Detection. `C` `F` [[paper](https://arxiv.org/abs/2303.13560)] [[code](https://github.com/MediaBrain-SJTU/CoCa3D)]
- **`ECCV 2022`** **V2X-ViT**: Vehicle-to-Everything Cooperative Perception with Vision Transformer. `C` `F` [[paper](https://doi.org/10.1007/978-3-031-19842-7_7)] [[code](https://github.com/DerrickXuNu/v2x-vit)]
- **`NeurIPS 2021`** **DiscoNet** — Learning distilled collaboration graph for multi-agent perception. `C` `F` [[paper](https://arxiv.org/abs/2111.00643)] [[code](https://github.com/ai4ce/DiscoNet)]
- **`ECCV 2020`** **V2VNet**: Vehicle-to-Vehicle Communication for Joint Perception and Prediction. `C` `F` [[paper](https://doi.org/10.1007/978-3-030-58536-5_36)]
- **`SEC 2019`** **F-Cooper**: Feature based cooperative perception for autonomous vehicle edge computing system using 3D point clouds. `C` `F` [[paper](https://doi.org/10.1145/3318216.3363300)]

#### 3.2.2 Sparse queries and instance features

- **`AAAI 2026`** **Chen et al.** — Vision-Only Gaussian Splatting for Collaborative Semantic Occupancy Prediction. `C` [[paper](https://arxiv.org/abs/2508.10936)] [[code](https://github.com/ChengChen2020/VOGS-CP)]
- **`WACV 2026`** **FocalComm**: Hard Instance-Aware Multi-Agent Perception. `C` `F` [[paper](https://arxiv.org/abs/2512.13982)] [[code](https://github.com/scdrand23/FocalComm)]
- **`AAAI 2026`** **SparseCoop**: Cooperative Perception with Kinematic-Grounded Queries. `C` `F` `H` [[paper](https://arxiv.org/abs/2512.06838)] [[code](https://github.com/wang-jh18-SVM/SparseCoop)]
- **`ICRA 2025`** **ACCO** — Is Discretization Fusion All You Need for Collaborative Perception? `C` `F` [[paper](https://arxiv.org/abs/2503.13946)] [[code](https://github.com/sidiangongyuan/ACCO)]
- **`IROS 2025`** **CoCMT**: Communication-Efficient Cross-Modal Transformer for Collaborative Perception. `C` [[paper](https://arxiv.org/abs/2503.13504)] [[code](https://github.com/tacogroup/COCMT)]
- **`ICRA 2025`** **CoopDETR**: A Unified Cooperative Perception Framework for 3D Detection via Object Query. `C` `F` [[paper](https://arxiv.org/abs/2502.19313)]
- **`ICCV 2025`** **CoopTrack**: Exploring End-to-End Learning for Efficient Cooperative Sequential Perception. `C` `F` `H` [[paper](https://arxiv.org/abs/2507.19239)] [[code](https://github.com/zhongjiaru/CoopTrack)]
- **`ICLR 2025`** **CPPC** — Point Cluster: A Compact Message Unit for Communication-Efficient Collaborative Perception. `C` `F` [[paper](https://arxiv.org/abs/2403.16635)]
- **`ICCV 2025`** **GSCOOP** — Communication-Efficient Multi-Vehicle Collaborative Semantic Segmentation via Sparse 3D Gaussian Sharing. `C` `F` [[paper](https://doi.org/10.1109/ICCV51701.2025.02658)] [[code](https://github.com/SHEVIP/GSCOOP)]
- **`CVPR 2025`** **SparseAlign**: A Fully Sparse Framework for Cooperative Object Detection. `F` `H` [[paper](https://arxiv.org/abs/2503.12982)]
- **`ICRA 2024`** **QUEST**: Query Stream for Practical Cooperative Perception. `C` `F` [[paper](https://arxiv.org/abs/2308.01804)]
- **`ICCV 2023`** **TransIFF**: An Instance-Level Feature Fusion Framework for Vehicle-Infrastructure Cooperative 3D Detection with Transformers. `C` `F` [[paper](https://doi.org/10.1109/ICCV51070.2023.01669)]

#### 3.3.1 The scene now: object lists, tracks, occupancy, and maps

- **`Sensors 2026`** **Castelino et al.** — Track-to-Track Fusion for Cooperative Perception Using Collective Perception Messages. `C` `F` [[paper](https://doi.org/10.3390/s26062003)]
- **`T-ITS 2026`** **Risk Occupancy**: A New and Efficient Paradigm Through Vehicle-Road-Cloud Collaboration. `C` [[paper](https://arxiv.org/abs/2408.07367)]
- **`ICRA 2024`** **DMSTrack** — Probabilistic 3D Multi-Object Cooperative Tracking for Autonomous Driving via Differentiable Multi-Sensor Kalman Filter. `C` `F` [[paper](https://arxiv.org/abs/2309.14655)] [[code](https://github.com/eddyhkchiu/DMSTrack)]
- **`NeurIPS 2024`** **V2X-Graph** — Learning Cooperative Trajectory Representations for Motion Forecasting. `C` `H` [[paper](https://arxiv.org/abs/2311.00371)] [[code](https://github.com/AIR-THU/V2X-Graph)]
- **`CVPR 2023`** **V2X-Seq**: A Large-Scale Sequential Dataset for Vehicle-Infrastructure Cooperative Perception and Forecasting. `C` `H` [[paper](https://arxiv.org/abs/2305.05938)] [[code](https://github.com/AIR-THU/DAIR-V2X-Seq)]
- **`SECON 2019`** **FusionEye**: Perception Sharing for Connected Vehicles and its Bandwidth-Accuracy Trade-offs. `C` [[paper](https://doi.org/10.1109/SAHCN.2019.8824839)]

#### 3.3.2 The future: predictions, intentions, plans, commitments, and recommendations

- **`TVT 2026`** **Gupta et al.** — Mitigating Degradation Attacks in Cooperative Autonomous Driving via Intention Sharing: A Vehicle-in-the-Loop Study. `I` [[paper](https://arxiv.org/abs/2609.10232)]
- **`T-ITS 2026`** **I2XTraj** — Knowledge-Informed Multi-Agent Trajectory Prediction at Signalized Intersections for Infrastructure-to-Everything. `C` `H` `I` [[paper](https://arxiv.org/abs/2501.13461)]
- **`arXiv 2026`** **Madjid et al.** — Collaborative Trajectory Prediction via Late Fusion. `C` `F` [[paper](https://arxiv.org/abs/2604.22973)] [[code](https://github.com/AV-Lab/Collab_Late_Trajectory_Prediction)]
- **`arXiv 2026`** **SwarmDrive**: Semantic V2V Coordination for Latency-Constrained Cooperative Autonomous Driving. `C` [[paper](https://arxiv.org/abs/2604.22852)]
- **`ICRA 2025`** **Co-MTP**: A Cooperative Trajectory Prediction Framework with Multi-Temporal Fusion for Autonomous Driving. `C` `F` `H` `I` [[paper](https://arxiv.org/abs/2502.16589)] [[code](https://xiaomiaozhang.github.io/Co-MTP/)]
- **`ECCVW 2025`** **MAPPO-PIS**: A Multi-agent Proximal Policy Optimization Method with Prior Intent Sharing for CAVs' Cooperative Decision-Making. `I` [[paper](https://arxiv.org/abs/2408.06656)] [[code](https://github.com/CCCC1dhcgd/A-MAPPO-PIS)]
- **`VTC 2025`** **Molina-Masegosa et al.** — Importance of Intent-Sharing for V2X-based Maneuver Coordination. `I` [[paper](https://arxiv.org/abs/2606.24203)]

#### 3.4 Language

- **`AAMAS 2026`** **CoopReflect**: Towards Natural Language Communication for Cooperative Autonomous Driving via Multi-Agent Learning. `C` `I` [[paper](https://arxiv.org/abs/2505.18334)] [[code](https://talking-vehicles.github.io/)]
- **`ICRA 2026`** **V2V-LLM**: Vehicle-to-Vehicle Cooperative Autonomous Driving with Multimodal Large Language Models. `C` `H` [[paper](https://arxiv.org/abs/2502.09980)] [[code](https://eddyhkchiu.github.io/v2vllm.github.io/)]
- **`CVPRW 2026`** **V2X-UniPool**: Unifying Multimodal Perception and Knowledge Reasoning for Autonomous Driving. `C` [[paper](https://arxiv.org/abs/2506.02580)] [[code](https://github.com/Xuewen2025/V2X-UniPool)]
- **`CVPRW 2025`** **LangCoop**: Collaborative Driving with Language. `I` [[paper](https://arxiv.org/abs/2504.13406)] [[code](https://xiangbogaobarry.github.io/LangCoop/)]
- **`arXiv 2024`** **Mahawatta Dona et al.** — Tapping in a Remote Vehicle's onboard LLM to Complement the Ego Vehicle's Field-of-View. `C` [[paper](https://arxiv.org/abs/2408.10794)] [[code](https://github.com/MalshaMahawatta/UseofLLM_AirDnD)]


<a name="delivery"></a>
### 📡 §4 Delivery: How is it selected and sent?

<details>
<summary>Taxonomy of delivery designs (Figure 5 of the survey).</summary>

<div align="center">
  <img src="assets/tree_delivery.png" alt="Taxonomy of delivery designs (Figure 5 of the survey)." width="85%" />
</div>

</details>

#### 4.1 Partner selection and topology

- **`ICRA 2024`** **ActFormer**: Scalable Collaborative Perception via Active Queries. `C` [[paper](https://arxiv.org/abs/2403.04968)]
- **`arXiv 2024`** **CE C-SLAMMOT** — Communication-Efficient Cooperative SLAMMOT via Determining the Number of Collaboration Vehicles. `C` [[paper](https://arxiv.org/abs/2411.17432)]
- **`TVT 2024`** **Select2Col**: Leveraging Spatial-Temporal Importance of Semantic Information for Efficient Collaborative Perception. `C` `F` [[paper](https://arxiv.org/abs/2307.16517)] [[code](https://github.com/huangqzj/Select2Col/)]
- **`arXiv 2023`** **Chiu and Smith** — Selective Communication for Cooperative Perception in End-to-End Autonomous Driving. `C` [[paper](https://arxiv.org/abs/2305.17181)]

#### 4.2 Content selection

- **`ICRA 2026`** **CaCP** — Communication-Efficient and Context-Adaptive Collaborative Perception. `C` `F` [[paper](https://doi.org/10.1109/icra57385.2026.11695847)]
- **`arXiv 2026`** **CoBEVT-DR** — Dense Coverage, Sparse Refinement: Byte-Constrained Cooperative Perception. [[paper](https://arxiv.org/abs/2609.29456)]
- **`ICLR 2026`** **CooperTrim**: Adaptive Data Selection for Uncertainty-Aware Cooperative Perception. `C` `F` [[paper](https://arxiv.org/abs/2602.13287)] [[code](https://cisl.ucr.edu/CooperTrim)]
- **`ICRA 2026`** **FadeLead** — Background Fades, Foreground Leads: Curriculum-Guided Background Pruning for Efficient Foreground-Centric Collaborative Perception. `C` `F` [[paper](https://arxiv.org/abs/2510.19250)]
- **`IROS 2026`** **HydraCollab**: Adaptive Collaborative Perception for Distributed Autonomous Systems. `C` [[paper](https://arxiv.org/abs/2607.00191)]
- **`TPAMI 2026`** **PragComm** — Pragmatic Communication in Multi-Agent Collaborative Perception. `C` `F` `H` [[paper](https://arxiv.org/abs/2401.12694)] [[code](https://github.com/PhyllisH/PragComm)]
- **`AAAI 2026`** **ZeRCP**: Towards Communication-Efficient Collaborative Perception and Future Scene Prediction via Request-Free Spatial Filtering. `C` `F` `H` [[paper](https://doi.org/10.1609/aaai.v40i35.40178)]
- **`CVPR 2025`** **CoSDH**: Communication-Efficient Collaborative Perception via Supply-Demand Awareness and Intermediate-Late Hybridization. `C` `F` [[paper](https://arxiv.org/abs/2503.03430)] [[code](https://github.com/Xu2729/CoSDH)]
- **`ICCV 2025`** **mmCooper**: A Multi-Agent Multi-Stage Communication-Efficient and Collaboration-Robust Cooperative Perception Framework. `C` [[paper](https://arxiv.org/abs/2501.12263)] [[code](https://github.com/tengjjj/mmCooper)]
- **`CVPR 2024`** **CodeFilling** — Communication-efficient collaborative perception via information filling with codebook. `C` [[paper](https://arxiv.org/abs/2405.04966)] [[code](https://github.com/PhyllisH/CodeFilling)]
- **`CVPR 2024`** **ERMVP**: Communication-Efficient and Collaboration-Robust Multi-Vehicle Perception in Challenging Environments. `C` `F` [[paper](https://doi.org/10.1109/CVPR52733.2024.01195)] [[code](https://github.com/Terry9a/ERMVP)]
- **`MLSP 2024`** **TOCOM-V2I** — Task-Oriented Communication for Vehicle-to-Infrastructure Cooperative Perception. `C` `F` [[paper](https://arxiv.org/abs/2407.20748)]
- **`NeurIPS 2023`** **How2comm**: Communication-Efficient and Collaboration-Pragmatic Multi-Agent Perception. `C` `F` `H` [[paper](https://doi.org/10.52202/075280-1093)] [[code](https://github.com/ydk122024/How2comm)]
- **`ICCV 2023`** **UMC**: A Unified Bandwidth-efficient and Multi-resolution based Collaborative Perception Framework. `C` `F` `H` [[paper](https://arxiv.org/abs/2303.12400)] [[code](https://github.com/ispc-lab/UMC)]
- **`NeurIPS 2022`** **Where2comm**: Communication-Efficient Collaborative Perception via Spatial Confidence Maps. `C` `F` [[paper](https://arxiv.org/abs/2209.12836)] [[code](https://github.com/MediaBrain-SJTU/where2comm)]

#### 4.3 Compression

- **`AAAI 2026`** **InfoCom**: Kilobyte-Scale Communication-Efficient Collaborative Perception with Information Bottleneck. [[paper](https://arxiv.org/abs/2512.10305)] [[code](https://weiquanmin.github.io/infocom)]
- **`ICLR 2026`** **RDcomm** — Rate-Distortion Optimized Pragmatic Communication for Collaborative Perception. `C` [[paper](https://arxiv.org/abs/2509.21994)]
- **`ICASSP 2026`** **ReVQom** — Residual Vector Quantization for Communication-Efficient Multi-Agent Perception. [[paper](https://arxiv.org/abs/2509.21464)]
- **`arXiv 2026`** **SemRD-V2X**: Closure-Guided Communication with Bounded Inference for Cooperative Perception. [[paper](https://arxiv.org/abs/2609.34353)]
- **`ECCV 2026`** **VQ-SOP** — Sparse-Aware Vector Quantization for Bandwidth-Efficient Collaborative 3D Semantic Occupancy Prediction. `C` `F` [[paper](https://arxiv.org/abs/2607.01928)]
- **`ICRA 2026`** **WaveComm**: Lightweight Communication for Collaborative Perception Via Wavelet Feature Distillation. [[paper](https://arxiv.org/abs/2603.13365)]
- **`ICRA 2025`** **DiffCP**: Ultra-low bit collaborative perception via diffusion model. `C` `F` [[paper](https://arxiv.org/abs/2409.19592)]
- **`J. Franklin Inst. 2024`** **Sheng et al.** — Semantic Communication for Cooperative Perception based on Importance Map. [[paper](https://arxiv.org/abs/2311.06498)]

#### 4.4 Timing: rate, triggers, and late messages

- **`ICCV 2025`** **CoST**: Efficient Collaborative Perception From Unified Spatiotemporal Perspective. `C` `F` `H` [[paper](https://arxiv.org/abs/2508.00359)] [[code](https://github.com/tzhhhh123/CoST)]

#### 4.5 Push versus pull: who decides, and what asking costs

- **`arXiv 2026`** **INTACT**: Ego-Guided Typed Sparse Evidence Retrieval for Heterogeneous Collaborative Perception. `C` `F` [[paper](https://arxiv.org/abs/2606.04437)]
- **`TCCN 2026`** **SimHARQ** — Semantic Communication for Cooperative Perception Using HARQ. [[paper](https://arxiv.org/abs/2409.09042)]
- **`ICML 2026`** **V2V-CCM** — Ask Less, See More: Communication-Conditioned Token Pruning for Vehicle-to-Vehicle Cooperative Autonomous Driving with Multimodal Large Language Models. `C` [[paper](https://proceedings.mlr.press/v306/sun26y.html)]
- **`CVPR 2026`** **WhisperNet**: A Scalable Solution for Bandwidth-Efficient Collaboration. `C` `F` [[paper](https://arxiv.org/abs/2603.01708)]
- **`ICRA 2025`** **Directed-CP**: Directed Collaborative Perception for Connected and Autonomous Vehicles via Proactive Attention. `C` [[paper](https://arxiv.org/abs/2409.08840)] [[code](https://github.com/yihangtao/Directed-CP)]
- **`T-ITS 2023`** **Learn2com** — Collaborative 3D Object Detection for Autonomous Vehicles via Learnable Communications. `C` `F` [[paper](https://arxiv.org/abs/2205.11849)]
- **`arXiv 2022`** **Chaveroche et al.** — Decentralized Cooperative Perception for Autonomous Vehicles: Learning to Value the Unknown. `C` [[paper](https://arxiv.org/abs/2301.01250)]

#### 4.6 What delivery costs, and how it is counted

- **`ECCV 2026`** **QuantV2X**: A Fully Quantized Multi-Agent System for Cooperative Perception. [[paper](https://arxiv.org/abs/2509.03704)] [[code](https://github.com/ucla-mobility/QuantV2X)]


<a name="fusion"></a>
### 🧮 §5 Fusion: Can the receiver use it?

<details>
<summary>Taxonomy of fusion designs (Figure 9 of the survey).</summary>

<div align="center">
  <img src="assets/tree_fusion.png" alt="Taxonomy of fusion designs (Figure 9 of the survey)." width="85%" />
</div>

</details>

#### 5.1 Fusion and conflict resolution

- **`arXiv 2026`** **Yang et al.** — Boxes or Features? Heterogeneous Collaborative Perception with a Partner That Trains Only on Its Own Data. `C` `F` [[paper](https://arxiv.org/abs/2612.01965)]
- **`ICRA 2026`** **CoBEVMoE**: Heterogeneity-Aware Feature Fusion with Dynamic Mixture-Of-Experts for Collaborative Perception. `C` [[paper](https://arxiv.org/abs/2509.17107)]
- **`arXiv 2026`** **CoGaussian**: Open-Vocabulary Gaussian-based Collaborative 3D Scene Understanding. `C` [[paper](https://arxiv.org/abs/2610.28530)]
- **`TCCN 2026`** **CollaMamba** — An Efficient Cross-Agent Spatial–Temporal Collaboration Framework for Environmental Perception in IoV. [[paper](https://arxiv.org/abs/2409.07714)]
- **`AAAI 2026`** **DiGS-CP** — From Discriminative to Generative: A Diffusion-Based Paradigm for Multi-Agent Collaborative Perception. `C` `F` [[paper](https://doi.org/10.1609/aaai.v40i6.42423)]
- **`NeurIPS 2026`** **FRUC**: Feedforward Dynamic Scene Reconstruction from Uncalibrated Collaborative Driving Views. `C` `H` [[paper](https://arxiv.org/abs/2605.29997)] [[code](https://github.com/yihangtao/FRUC)]
- **`CVPR 2026`** **HRCP** — Hybrid Robust Collaborative Perception with LiDAR-4D Radar Fusion under Adverse Weather Conditions. `C` `F` [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Yang_Hybrid_Robust_Collaborative_Perception_with_LiDAR-4D_Radar_Fusion_under_Adverse_CVPR_2026_paper.html)]
- **`arXiv 2026`** **Inter-Geo** — Inter-3D VQA: A Roadside Multimodal Benchmark for 3D Spatiotemporally Grounded Visual Question Answering. `C` `F` [[paper](https://arxiv.org/abs/2608.28762)] [[code](https://github.com/ASU-Suo-Lab/Inter-3D-VQA)]
- **`NeurIPS 2026`** **LR-V2X**: Loss Resilient Collaborative Perception under Low-Bandwidth Communication. `C` `F` [[paper](https://arxiv.org/abs/2610.11264)] [[code](https://github.com/sidiangongyuan/LR-V2X)]
- **`arXiv 2026`** **Pippuri et al.** — Multi-Observer Vehicle Localization Case Study with Roadside Radar and Connected Vehicle Sensing. `C` [[paper](https://arxiv.org/abs/2608.16966)]
- **`arXiv 2026`** **ProSD-Occ** — InfraOcc: An Infrastructure Occupancy Benchmark with Static-to-Dynamic Reasoning. `C` `F` [[paper](https://arxiv.org/abs/2608.30657)]
- **`arXiv 2026`** **Sparse2comm**: Towards Robust Cooperative 3D Object Detection. `C` [[paper](https://arxiv.org/abs/2610.08573)]
- **`arXiv 2026`** **VeriFuse**: Bounded Vision-Language Arbitration and Reason-Guided Refinement for Cooperative 3D Perception. [[paper](https://arxiv.org/abs/2609.21323)] [[code](https://github.com/VeriFuse-Anonymous/VeriFuse)]
- **`arXiv 2025`** **CoDiff**: Robust Collaborative 3D Object Detection via Diffusion-Based Feature Realignment. [[paper](https://arxiv.org/abs/2502.14891)]
- **`CVPR 2024`** **CoHFF** — Collaborative Semantic Occupancy Prediction with Hybrid Feature Fusion in Connected Automated Vehicles. `C` [[paper](https://arxiv.org/abs/2402.07635)] [[code](https://github.com/rruisong/CoHFF)]
- **`T-ITS 2024`** **V2VFormer++**: Multi-Modal Vehicle-to-Vehicle Cooperative Perception via Global-Local Transformer. `C` `F` [[paper](https://doi.org/10.1109/TITS.2023.3314919)]
- **`WACV 2023`** **AdaFusion** — Adaptive Feature Fusion for Cooperative Perception using LiDAR Point Clouds. `C` `F` [[paper](https://arxiv.org/abs/2208.00116)]
- **`CoRL 2023`** **BM2CP**: Efficient Collaborative Perception with LiDAR-Camera Modalities. `C` `F` [[paper](https://arxiv.org/abs/2310.14702)] [[code](https://github.com/byzhaoAI/BM2CP)]
- **`ICCV 2023`** **SCOPE** — Spatio-Temporal Domain Awareness for Multi-Agent Collaborative Perception. `C` `F` [[paper](https://arxiv.org/abs/2307.13929)] [[code](https://github.com/starfdu1418/SCOPE)]
- **`Sensors 2021`** **Godoy et al.** — A Grid-Based Framework for Collective Perception in Autonomous Vehicles. `C` `H` [[paper](https://doi.org/10.3390/s21030744)]
- **`ITSC 2021`** **Lima et al.** — Data Fusion with Split Covariance Intersection for Cooperative Perception. [[paper](https://doi.org/10.1109/ITSC48978.2021.9564963)] [[code](https://gitlab.utc.fr/-/snippets/52)]

#### 5.2 Spatial alignment and identity

- **`arXiv 2026`** **CARNet**: End-to-End Coupled Association-Recognition Network for Fine-Grained Multi-Drone Collaborative Detection. `C` `F` [[paper](https://arxiv.org/abs/2610.26312)]
- **`ECCV 2026`** **CoGoal3D**: Collaborative 3D Object Detection with 3D-Aware Fusion and Refinement. `C` `F` [[paper](https://arxiv.org/abs/2607.19036)]
- **`arXiv 2026`** **FFBL-Coop**: Association-Decoupled Cooperative 3D Multi-Object Tracking. `C` `F` [[paper](https://arxiv.org/abs/2610.01750)]
- **`ECCV 2026`** **FusionTrack**: Collaborative Multi-object Tracking with Arbitrary Multi-UAV. `C` `F` `H` [[paper](https://doi.org/10.1007/978-3-032-37335-9_33)] [[code](https://github.com/acs-coder/FusionTrack)]
- **`CVPR 2026`** **GSV2X**: Geometry-Aware Uncertainty Modeling and Orthogonal Fusion for Robust Roadside Perception. [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Xu_GSV2X_Geometry-Aware_Uncertainty_Modeling_and_Orthogonal_Fusion_for_Robust_Roadside_CVPR_2026_paper.html)]
- **`CVPR 2026`** **Long-SCOPE**: Fully Sparse Long-Range Cooperative 3D Perception. `C` `F` [[paper](https://arxiv.org/abs/2604.09206)]
- **`IROS 2025`** **NOPE** — Non-Overlap-Aware Egocentric Pose Estimation for Collaborative Perception in Connected Autonomy. [[paper](https://arxiv.org/abs/2506.14180)]
- **`RA-L 2024`** **CBM** — A Spatial Calibration Method for Robust Cooperative Perception. [[paper](https://arxiv.org/abs/2304.12033)] [[code](https://github.com/zhyingS/CBM)]
- **`ICRA 2024`** **FreeAlign** — Robust Collaborative Perception without External Localization and Clock Devices. [[paper](https://arxiv.org/abs/2405.02965)]
- **`CVPR 2024`** **MRCNet** — Multi-Agent Collaborative Perception via Motion-Aware Robust Communication Network. [[paper](https://doi.org/10.1109/CVPR52733.2024.01449)] [[code](https://github.com/IndigoChildren/collaborative-perception-MRCNet)]
- **`ACM MM 2024`** **RoCo**: Robust Cooperative Perception By Iterative Object Matching and Pose Adjustment. [[paper](https://arxiv.org/abs/2408.00257)] [[code](https://github.com/HuangZhe885/RoCo)]
- **`ICRA 2023`** **CoAlign** — Robust Collaborative 3D Object Detection in Presence of Pose Errors. [[paper](https://arxiv.org/abs/2211.07214)] [[code](https://github.com/yifanlu0227/CoAlign)]
- **`IV 2023`** **OptiMatch** — A Cooperative Perception System Robust to Localization Errors. [[paper](https://arxiv.org/abs/2210.06289)]
- **`CoRL 2021`** **Vadivelu et al.** — Learning to Communicate and Correct Pose Errors. [[paper](https://arxiv.org/abs/2011.05289)]
- **`Sensors 2020`** **Chen et al.** — Robust Cooperative Multi-Vehicle Tracking with Inaccurate Self-Localization Based on On-Board Sensors and Inter-Vehicle Communication. `C` `F` [[paper](https://doi.org/10.3390/s20113212)]
- **`RSS 2020`** **Gao et al.** — Regularized Graph Matching for Correspondence Identification under Uncertainty in Collaborative Perception. [[paper](https://doi.org/10.15607/RSS.2020.XVI.012)]
- **`Sensors 2020`** **VBI-CT** — Multi-Vehicle Cooperative Target Tracking with Time-Varying Localization Uncertainty via Recursive Variational Bayesian Inference. `F` [[paper](https://doi.org/10.3390/s20226487)]

#### 5.3 Time: evidence and the current estimate

- **`CVPR 2026`** **CATNet**: Collaborative Alignment and Transformation Network for Cooperative Perception. `C` [[paper](https://arxiv.org/abs/2603.05255)]
- **`arXiv 2026`** **EgoRefine**: Ego-Referenced Predictive Alignment and Trajectory-Conditioned Reliability-Aware Fusion for Asynchronous Collaborative Perception. `C` [[paper](https://arxiv.org/abs/2610.00319)]
- **`arXiv 2026`** **Yazgan et al.** — Temporal Residual Bottleneck for Robust Asynchronous Collaborative Perception. [[paper](https://arxiv.org/abs/2610.10090)]
- **`AAAI 2025`** **BEVSync**: Asynchronous Data Alignment for Camera-based Vehicle-Infrastructure Cooperative Perception Under Uncertain Delays. `H` [[paper](https://doi.org/10.1609/aaai.v39i14.33611)]
- **`ICRA 2025`** **CoDynTrust**: Robust Asynchronous Collaborative Perception via Dynamic Feature Trust Modulus. [[paper](https://arxiv.org/abs/2502.08169)] [[code](https://github.com/CrazyShout/CoDynTrust)]
- **`IoT-J 2025`** **LET-VIC** — LiDAR-Based End-to-End Temporal Perception for Vehicle-Infrastructure Cooperation. `C` `H` [[paper](https://arxiv.org/abs/2411.14927)]
- **`WACV 2025`** **LRCP** — Latency Robust Cooperative Perception Using Asynchronous Feature Fusion. [[paper](https://doi.org/10.1109/WACV61041.2025.00476)] [[code](https://github.com/JesseWong333/LRCP)]
- **`CVPR 2025`** **TraF-Align**: Trajectory-aware Feature Alignment for Asynchronous Multi-agent Perception. `C` `H` [[paper](https://arxiv.org/abs/2503.19391)] [[code](https://github.com/zhyingS/TraF-Align)]
- **`ITSC 2024`** **CTCE** — Leveraging Temporal Contexts to Enhance Vehicle-Infrastructure Cooperative Perception. `C` `H` [[paper](https://arxiv.org/abs/2408.10531)]
- **`T-ITS 2024`** **Dao et al.** — Practical Collaborative Perception: A Framework for Asynchronous and Multi-Agent 3D Object Detection. `C` `F` `H` [[paper](https://arxiv.org/abs/2307.01462)] [[code](https://github.com/quan-dao/practical-collab-perception)]
- **`IV 2024`** **TempCoBEV** — Unlocking Past Information: Temporal Embeddings in Cooperative Bird's Eye View Prediction. `C` `H` [[paper](https://arxiv.org/abs/2401.14325)] [[code](https://github.com/cvims/TempCoBEV)]
- **`NeurIPS 2023`** **CoBEVFlow** — Asynchrony-Robust Collaborative Perception via Bird's Eye View Flow. [[paper](https://arxiv.org/abs/2309.16940)] [[code](https://github.com/MediaBrain-SJTU/CoBEVFlow)]
- **`NeurIPS 2023`** **FFNet** — Flow-Based Feature Fusion for Vehicle-Infrastructure Cooperative 3D Object Detection. [[paper](https://arxiv.org/abs/2303.10552)] [[code](https://github.com/haibao-yu/FFNet-VIC3D)]
- **`MobiCom 2023`** **RAO** — Robust Real-time Multi-vehicle Collaboration on Asynchronous Sensors. `C` `F` [[paper](https://doi.org/10.1145/3570361.3613271)]
- **`ECCV 2022`** **SyncNet** — Latency-Aware Collaborative Perception. [[paper](https://arxiv.org/abs/2207.08560)] [[code](https://github.com/MediaBrain-SJTU/SyncNet)]

#### 5.4 Uncertainty, trust, and fallback

- **`T-ITS 2026`** **AFFormer**: Adaptive Feature Fusion Transformer for V2X Cooperative Perception under Channel Impairments. [[paper](https://arxiv.org/abs/2605.01888)] [[code](https://github.com/zoeyzhouxi/AFFormer)]
- **`ICML 2026`** **Cerberus** — The Latent Guardian: Defending Collaborative Perception via Feature-Level Consistency Verification. [[paper](https://proceedings.mlr.press/v306/zhang26cs.html)]
- **`arXiv 2026`** **CoCam4D**: Geometry-Aware Cooperative 4D Perception for Camera-Only Autonomous Driving. `C` `F` [[paper](https://arxiv.org/abs/2610.11577)]
- **`CVPR 2026`** **CoopDiff**: A Diffusion-Guided Approach for Cooperation under Corruptions. `C` [[paper](https://arxiv.org/abs/2603.01688)]
- **`AAAI 2026`** **CP-FREEZER**: Latency Attacks Against Vehicular Cooperative Perception. [[paper](https://doi.org/10.1609/aaai.v40i2.37082)] [[code](https://github.com/WiSeR-Lab/CP-FREEZER)]
- **`TDSC 2026`** **GCP**: Guarded Collaborative Perception With Spatial-Temporal Aware Malicious Agent Detection. [[paper](https://arxiv.org/abs/2501.02450)] [[code](https://github.com/yihangtao/GCP.git)]
- **`CVPR 2026`** **MVIG** — Learning Mutual View Information Graph for Adaptive Adversarial Collaborative Perception. [[paper](https://arxiv.org/abs/2602.19596)]
- **`CVPR 2026`** **PRBI** — All Vehicles Can Lie: Efficient Adversarial Defense in Fully Untrusted-Vehicle Collaborative Perception via Pseudo-Random Bayesian Inference. [[paper](https://arxiv.org/abs/2603.08498)]
- **`IROS 2026`** **RCDM** — Plug-And-Play Reweighting for Resilient Collaborative Decision-Making in Connected Autonomous Driving. `C` [[paper](https://arxiv.org/abs/2607.10037)]
- **`arXiv 2026`** **SABER** — Don't Let One Lie Survive A Hundred Truths: A Selective Bayesian Trust Estimator for Collaborative Perception. [[paper](https://arxiv.org/abs/2610.07875)]
- **`ECCV 2026`** **UECP**: Uncertainty-Enhanced Collaborative Perception. `C` `F` [[paper](https://arxiv.org/abs/2606.23046)]
- **`AAAI 2025`** **CP-Guard**: Malicious Agent Detection and Defense in Collaborative Bird's Eye View Perception. [[paper](https://arxiv.org/abs/2412.12000)] [[code](https://github.com/CP-Security/CP-Guard)]
- **`arXiv 2025`** **SafeCoop**: Unravelling Full Stack Safety in Agentic Collaborative Driving. `I` [[paper](https://arxiv.org/abs/2510.18123)] [[code](https://github.com/taco-group/SafeCoop)]
- **`ICRA 2024`** **AdvGPS**: Adversarial GPS for Multi-Agent Perception Attack. [[paper](https://arxiv.org/abs/2401.17499)] [[code](https://github.com/jinlong17/AdvGPS)]
- **`RA-L 2024`** **MOT-CUP** — Collaborative Multi-Object Tracking With Conformal Uncertainty Propagation. `C` [[paper](https://arxiv.org/abs/2303.14346)] [[code](https://coperception.github.io/MOT-CUP/)]
- **`USENIX Security 2024`** **Zhang et al.** — On Data Fabrication in Collaborative Vehicular Perception: Attacks and Countermeasures. [[paper](https://arxiv.org/abs/2309.12955)] [[code](https://github.com/zqzqz/AdvCollaborativePerception)]
- **`ICRA 2023`** **Double-M** — Uncertainty Quantification of Collaborative Detection for Self-Driving. [[paper](https://arxiv.org/abs/2209.08162)] [[code](https://coperception.github.io/double-m-quantification/)]
- **`T-IV 2023`** **LCRNet** — Learning for Vehicle-to-Vehicle Cooperative Perception Under Lossy Communication. [[paper](https://arxiv.org/abs/2212.08273)] [[code](https://github.com/jinlong17/V2VLC)]
- **`ICCV 2023`** **ROBOSAC** — Among Us: Adversarially Robust Collaborative Perception by Consensus. [[paper](https://arxiv.org/abs/2303.09495)] [[code](https://github.com/coperception/ROBOSAC)]
- **`ICCV 2021`** **Tu et al.** — Adversarial Attacks On Multi-Agent Communication. [[paper](https://arxiv.org/abs/2101.06560)]
- **`IV 2020`** **TruPercept**: Trust Modelling for Autonomous Vehicle Cooperative Perception from Synthetic Data. `C` `F` [[paper](https://arxiv.org/abs/1909.07867)] [[code](https://tinyurl.com/y2nwy52o)]


<a name="decision"></a>
### 🧭 §6 Decision: Does the decision change?

<details>
<summary>Taxonomy of decision designs (Figure 11 of the survey).</summary>

<div align="center">
  <img src="assets/tree_decision.png" alt="Taxonomy of decision designs (Figure 11 of the survey)." width="85%" />
</div>

</details>

#### 6.1 Prediction with shared information

- **`RA-L 2025`** **CMP**: Cooperative Motion Prediction With Multi-Agent Communication. `C` `F` `H` [[paper](https://arxiv.org/abs/2403.17916)] [[code](https://github.com/tasl-lab/CMP)]
- **`IROS 2025`** **CoPAD**: Multi-source Trajectory Fusion and Cooperative Trajectory Prediction with Anchor-oriented Decoder in V2X Scenarios. `C` `F` `H` [[paper](https://arxiv.org/abs/2509.15984)]
- **`arXiv 2025`** **V2X-RECT**: An Efficient V2X Trajectory Prediction Framework via Redundant Interaction Filtering and Tracking Error Correction. `C` `H` [[paper](https://arxiv.org/abs/2511.17941)]
- **`VEHITS 2024`** **Klöppel-Gersdorf and Otto** — Using V2X-Information for Trajectory Prediction at Urban Intersections. `C` `H` [[paper](https://doi.org/10.5220/0012735600003702)]
- **`CICTP 2024`** **MSMA**: Multi-Agent Trajectory Prediction in Connected and Autonomous Vehicle Environment with Multi-Source Data Integration. `C` `F` [[paper](https://arxiv.org/abs/2407.21310)] [[code](https://github.com/xichennn/MSMA)]
- **`arXiv 2024`** **V2INet** — Conformal Trajectory Prediction with Multi-View Data Integration in Cooperative Driving. `C` `H` [[paper](https://arxiv.org/abs/2408.00374)] [[code](https://github.com/xichennn/V2I_trajectory_prediction)]
- **`GLOBECOM 2023`** **Benhelal et al.** — Towards Edge-Assisted Trajectory Prediction for Connected Autonomous Vehicles. [[paper](https://doi.org/10.1109/GLOBECOM54140.2023.10437498)]
- **`Sensors 2023`** **Wang et al.** — Real-Time Trajectory Prediction Method for Intelligent Connected Vehicles in Urban Intersection Scenarios. `F` [[paper](https://doi.org/10.3390/s23062950)]

#### 6.2 Ego planning with shared information

- **`ICRA 2026`** **CooperDrive**: Enhancing Driving Decisions Through Cooperative Perception. `C` [[paper](https://arxiv.org/abs/2604.14454)]
- **`arXiv 2026`** **Defer to Plan**: Adaptive Multi-Agent Fusion for End-to-End V2X Driving. `C` [[paper](https://arxiv.org/abs/2607.19774)]
- **`arXiv 2026`** **G-MARK**: Grounded Multi-Agent Reasoning for Cooperative Driving via Knowledge Graphs. `C` [[paper](https://arxiv.org/abs/2608.19964)] [[code](https://github.com/bhavyagupta98/g-mark)]
- **`AAMAS 2026`** **UNCAP**: Uncertainty-Guided Neurosymbolic Planning Using Natural Language Communication for Cooperative Autonomous Vehicles. `C` `F` [[paper](https://arxiv.org/abs/2510.12992)] [[code](https://github.com/uncap-project/uncap-project.github.io)]
- **`AAAI 2026`** **UniMM-V2X**: MoE-Enhanced Multi-Level Fusion for End-to-End Cooperative Autonomous Driving. `C` `F` `I` [[paper](https://doi.org/10.1609/aaai.v40i11.37870)] [[code](https://github.com/Souig/UniMM-V2X)]
- **`ICRA 2026`** **V2V-GoT**: Vehicle-to-Vehicle Cooperative Autonomous Driving with Multimodal Large Language Models and Graph-of-Thoughts. `C` `H` `I` [[paper](https://arxiv.org/abs/2509.18053)] [[code](https://github.com/eddyhkchiu/V2V-GoT)]
- **`TR-C 2026`** **V2X-VLM**: End-to-End V2X Cooperative Autonomous Driving Through Large Vision-Language Models. `C` `F` [[paper](https://arxiv.org/abs/2408.09251)]
- **`arXiv 2026`** **V2X-WAM**: A Cooperative World Action Model for End-to-End Autonomous Driving. `C` `F` `H` [[paper](https://arxiv.org/abs/2609.37098)]
- **`IROS 2025`** **CooperRisk**: A Driving Risk Quantification Pipeline with Multi-Agent Cooperative Perception and Prediction. `C` `H` [[paper](https://arxiv.org/abs/2506.15868)]
- **`AAAI 2025`** **UniV2X** — End-to-End Autonomous Driving Through V2X Cooperation. `C` `F` [[paper](https://doi.org/10.1609/aaai.v39i9.33040)] [[code](https://github.com/AIR-THU/UniV2X)]
- **`TVT 2023`** **Li et al.** — Edge-Assisted V2X Motion Planning and Power Control Under Channel Uncertainty. `F` [[paper](https://arxiv.org/abs/2212.06459)]
- **`ITSC 2023`** **Parada et al.** — An End-to-End Collaborative Learning Approach for Connected Autonomous Vehicles in Occluded Scenarios. `C` [[paper](https://arxiv.org/abs/2412.08562)]
- **`IROS 2023`** **V2X-Lead**: LiDAR-Based End-to-End Autonomous Driving with Vehicle-to-Everything Communication Integration. `C` `H` [[paper](https://arxiv.org/abs/2309.15252)]
- **`T-IV 2023`** **Wang et al.** — Conflict Analysis for Cooperative Maneuvering With Status and Intent Sharing via V2X Communication. `C` `H` `I` [[paper](https://doi.org/10.1109/TIV.2022.3149796)]
- **`CVPR 2022`** **Coopernaut**: End-to-End Driving with Cooperative Perception for Networked Vehicles. `C` [[paper](https://arxiv.org/abs/2205.02222)] [[code](https://github.com/UT-Austin-RPL/Coopernaut)]
- **`RTAS 2022`** **IAAD** — Brief Industry Paper: The Necessity of Adaptive Data Fusion in Infrastructure-Augmented Autonomous Driving System. `C` [[paper](https://arxiv.org/abs/2207.00737)]
- **`Sensors 2021`** **Shan et al.** — Demonstrations of Cooperative Perception: Safety and Robustness in Connected and Automated Vehicle Operations. `C` [[paper](https://arxiv.org/abs/2011.08581)]

#### 6.3 Joint decisions among acting participants

- **`TMM 2026`** **CoLMIN**: LLM-based Multi-Decision Path Negotiation for Cooperative Autonomous Driving. `I` [[paper](https://arxiv.org/abs/2609.04807)] [[code](https://github.com/HuangZhe885/CoLMIN)]
- **`arXiv 2026`** **LACO**: Adaptive Latent Communication for Collaborative Driving. `C` `I` [[paper](https://arxiv.org/abs/2605.22504)]
- **`IV 2026`** **MAD** — Managed Automated Driving (MAD): Real-World Demonstration of Infrastructure Controlled Vehicle Automation. `C` `I` [[paper](https://doi.org/10.1109/IV66570.2026.11624016)]
- **`arXiv 2026`** **Molina-Masegosa et al.** — When Cooperation Should End: Maneuver Coordination Cancellation for Connected Automated Driving. `I` [[paper](https://arxiv.org/abs/2606.22052)]
- **`arXiv 2026`** **SIGN-MAPPO**: State-Intent-Aware Graph Multi-Agent Reinforcement Learning for Cooperative Driving under Imperfect V2X. `H` `I` [[paper](https://arxiv.org/abs/2610.15577)]
- **`TVT 2025`** **CoDrivingLLM** — Towards Interactive and Learnable Cooperative Driving Automation: A Large Language Model-Driven Decision-Making Framework. `C` `I` [[paper](https://arxiv.org/abs/2409.12812)] [[code](https://github.com/FanGShiYuu/CoDrivingLLM)]
- **`ICCV 2025`** **CoLMDriver**: LLM-based Negotiation Benefits Cooperative Autonomous Driving. `I` [[paper](https://arxiv.org/abs/2503.08683)] [[code](https://github.com/cxliu0314/CoLMDriver)]
- **`SDM 2025`** **CoMAL**: Collaborative Multi-Agent Large Language Models for Mixed-Autonomy Traffic. `I` [[paper](https://arxiv.org/abs/2410.14368)] [[code](https://github.com/Hyan-Yao/CoMAL)]
- **`IV 2025`** **Cui et al.** — A Vehicle-Infrastructure Multi-layer Cooperative Decision-making Framework. `I` [[paper](https://arxiv.org/abs/2503.16552)]
- **`RA-L 2025`** **DRLACP** — Unveiling Uncertainty-Aware Autonomous Cooperative Learning Based Planning Strategy. `C` `F` [[paper](https://arxiv.org/abs/2510.11041)]
- **`arXiv 2024`** **AgentsCoDriver**: Large Language Model Empowered Collaborative Driving with Lifelong Learning. `C` `I` [[paper](https://arxiv.org/abs/2404.06345)]
- **`ITSC 2021`** **AutoMCM**: Maneuver Coordination Service with Abstracted Functions for Autonomous Driving. `I` [[paper](https://arxiv.org/abs/2107.06627)]
- **`VTC 2021`** **Hirata et al.** — Roadside-Assisted Cooperative Planning using Future Path Sharing for Autonomous Driving. `I` [[paper](https://arxiv.org/abs/2108.04629)]
- **`MSWiM 2021`** **Häfner et al.** — Preventing Failures of Cooperative Maneuvers Among Connected and Automated Vehicles. `I` [[paper](https://doi.org/10.1145/3479239.3485721)]

#### 6.4 When the decision shapes what is shared

- **`arXiv 2026`** **ITS Fairy**: Occlusion Assistance Selected Against a Recipient's Own Perception Reports. `C` [[paper](https://arxiv.org/abs/2609.31429)]
- **`arXiv 2026`** **RiSe** — Towards Efficient 3D Object Detection for Vehicle-Infrastructure Collaboration via Risk-Intent Selection. `C` [[paper](https://arxiv.org/abs/2601.03001)]
- **`arXiv 2026`** **Saz and Fekri** — Goal-Oriented Semantic Communication for Logical Decision Making. `C` [[paper](https://arxiv.org/abs/2604.19614)] [[code](https://github.com/ahmetfsaz/LogiCity)]
- **`arXiv 2026`** **Saz et al.** — Goal-Oriented Logic-based Semantic Communication for Neuro-Symbolic Reasoning with Applications onto Autonomous Driving. `C` [[paper](https://arxiv.org/abs/2608.00878)] [[code](https://github.com/ahmetfsaz/GOLBSCNSR)]
- **`TPAMI 2025`** **CoDriving** — Toward Collaborative Autonomous Driving: Simulation Platform and End-to-End System. `C` [[paper](https://arxiv.org/abs/2404.09496)] [[code](https://github.com/CollaborativePerception/V2Xverse)]
- **`T-ITS 2025`** **Select2Drive**: Pragmatic Communications for Real-Time Collaborative Autonomous Driving. `C` [[paper](https://arxiv.org/abs/2501.12040)] [[code](https://github.com/zjunice)]
- **`arXiv 2025`** **SRA-CP**: Spontaneous Risk-Aware Selective Cooperative Perception. `C` [[paper](https://arxiv.org/abs/2511.17461)]
- **`arXiv 2024`** **CPoD** — Situation-aware Autonomous Driving Decision Making with Cooperative Perception on Demand. `C` `I` [[paper](https://arxiv.org/abs/2409.01504)]
- **`ICRA 2023`** **MATE** — Communication-Critical Planning via Multi-Agent Trajectory Exchange. `C` [[paper](https://arxiv.org/abs/2303.06080)]
- **`MobiSys 2022`** **AutoCast**: Scalable Infrastructure-less Cooperative Perception for Distributed Collaborative Driving. `C` [[paper](https://arxiv.org/abs/2112.14947)]

#### 6.5 When perception value and decision value diverge

- **`arXiv 2026`** **MDrive**: Benchmarking Closed-Loop Cooperative Driving for End-to-End Multi-agent Systems. `C` `I` [[paper](https://arxiv.org/abs/2605.10904)] [[code](https://mdrive-challenge.github.io/)]


<a name="generalization"></a>
### 🌍 §7 Generalization: Does what is learned hold in deployment?

<details>
<summary>Taxonomy of generalization designs (Figure 14 of the survey).</summary>

<div align="center">
  <img src="assets/tree_generalization.png" alt="Taxonomy of generalization designs (Figure 14 of the survey)." width="85%" />
</div>

</details>

#### 7.1 Deployment conditions: pose error, delay, and loss

- **`ECCV 2026`** **NoiseGT** — Noise Is a Good Teacher: A Noise-Driven Framework for Robust Collaborative Perception. [[paper](https://doi.org/10.1007/978-3-032-37196-6_30)]

#### 7.2 New and heterogeneous partners

- **`arXiv 2026`** **ALF** — Adaptation-Free Heterogeneous Collaborative Perception with Unseen Agent Configurations. [[paper](https://arxiv.org/abs/2605.26642)]
- **`arXiv 2026`** **BOLT**: Online Lightweight Adaptation for Preparation-Free Heterogeneous Cooperative Perception. `C` `F` [[paper](https://arxiv.org/abs/2605.00405)] [[code](https://github.com/sidiangongyuan/BOLT)]
- **`ICML 2026`** **CauseCollab**: Causal Unified and Modality-Agnostic Network for Heterogeneous Collaborative Perception. [[paper](https://arxiv.org/abs/2609.03818)]
- **`CVPR 2026`** **CodeAlign** — Linking Modality Isolation in Heterogeneous Collaborative Perception. [[paper](https://arxiv.org/abs/2603.00609)] [[code](https://github.com/cxliu0314/CodeAlign)]
- **`TMC 2026`** **CoDS**: Enhancing Collaborative Perception in Heterogeneous Scenarios via Domain Separation. [[paper](https://arxiv.org/abs/2510.13432)]
- **`ICLR 2026`** **GT-Space**: Enhancing Heterogeneous Collaborative Perception with Ground Truth Feature Space. [[paper](https://arxiv.org/abs/2603.19308)] [[code](https://github.com/KingScar/GT-Space)]
- **`ECCV 2026`** **HERO**: Heterogeneous Evidential Robust Object-Level Collaborative Perception. `C` [[paper](https://doi.org/10.1007/978-3-032-37467-7_33)]
- **`IROS 2026`** **HeteroPrompt**: A Real-Time and Privacy-Preserving Heterogeneous Collaborative Perception Framework. [[paper](https://arxiv.org/abs/2607.26283)]
- **`arXiv 2026`** **HyDRA**: Hybrid Domain-Aware Robust Architecture for Heterogeneous Collaborative Perception. [[paper](https://arxiv.org/abs/2603.23975)]
- **`CVPR Findings 2026`** **PEARL**: A Lightweight Prompt-based Feature Interpreter Framework for Real-Time, Anonymous, and Heterogeneous Collaborative Perception. [[paper](https://arxiv.org/abs/2609.27123)] [[code](https://github.com/arminmaleki007/PEARL)]
- **`ICLR 2026`** **SiMO**: Single-Modality-Operable Multimodal Collaborative Perception. [[paper](https://arxiv.org/abs/2603.08240)]
- **`ICML 2026`** **UniTrans** — One Model to Translate Them All: Universal Any-to-Any Translation for Heterogeneous Collaborative Perception. [[paper](https://arxiv.org/abs/2605.17907)] [[code](https://github.com/CheeryLeeyy/UniTrans)]
- **`ICML 2026`** **X-MoGe**: A Cross-Modal Adaptation Framework with Mixture-of-Experts and Geometry Guidance for Heterogeneous Collaborative Perception. [[paper](https://proceedings.mlr.press/v306/lin26y.html)]
- **`NeurIPS 2025`** **GenComm** — Pragmatic Heterogeneous Collaborative Perception via Generative Communication Mechanism. [[paper](https://arxiv.org/abs/2510.19618)] [[code](https://github.com/jeffreychou777/GenComm)]
- **`arXiv 2025`** **HeatV2X**: Scalable Heterogeneous Collaborative Perception via Efficient Alignment and Interaction. [[paper](https://arxiv.org/abs/2511.10211)]
- **`AAAI 2025`** **Lu et al.** — Privacy-Preserving V2X Collaborative Perception Integrating Unknown Collaborators. [[paper](https://doi.org/10.1609/aaai.v39i6.32619)]
- **`NeurIPS 2025`** **NegoCollab**: A Common Representation Negotiation Approach for Heterogeneous Collaborative Perception. [[paper](https://arxiv.org/abs/2510.27647)]
- **`ICCV 2025`** **PHCP** — You Share Beliefs, I Adapt: Progressive Heterogeneous Collaborative Perception. [[paper](https://arxiv.org/abs/2509.09310)] [[code](https://github.com/sihaoo1/PHCP)]
- **`WEVJ 2025`** **PnPDA+**: A Meta Feature-Guided Domain Adapter for Collaborative Perception. [[paper](https://doi.org/10.3390/wevj16070343)]
- **`CVPR 2025`** **PolyInter** — One is Plenty: A Polymorphic Feature Interpreter for Immutable Heterogeneous Collaborative Perception. [[paper](https://arxiv.org/abs/2411.16799)] [[code](https://github.com/yuchen-xia/PolyInter)]
- **`ICLR 2025`** **STAMP**: Scalable Task- And Model-agnostic Collaborative Perception. [[paper](https://arxiv.org/abs/2501.18616)] [[code](https://github.com/taco-group/STAMP)]
- **`AAAI 2024`** **DI-V2X**: Learning Domain-Invariant Representation for Vehicle-Infrastructure Collaborative 3D Object Detection. [[paper](https://arxiv.org/abs/2312.15742)] [[code](https://github.com/Serenos/DI-V2X)]
- **`ICLR 2024`** **HEAL** — An Extensible Framework for Open Heterogeneous Collaborative Perception. [[paper](https://arxiv.org/abs/2401.13964)] [[code](https://github.com/yifanlu0227/HEAL)]
- **`ECCV 2024`** **PnPDA** — Plug and Play: A Representation Enhanced Domain Adapter for Collaborative Perception. [[paper](https://doi.org/10.1007/978-3-031-73004-7_17)] [[code](https://github.com/luotianyou349/PnPDA)]
- **`ICCV 2023`** **HM-ViT**: Hetero-modal Vehicle-to-Vehicle Cooperative Perception with Vision Transformer. `C` `F` [[paper](https://arxiv.org/abs/2304.10628)] [[code](https://github.com/XHwind/HM-ViT)]
- **`ICRA 2023`** **MPDA** — Bridging the Domain Gap for Multi-Agent Perception. `C` [[paper](https://arxiv.org/abs/2210.08451)] [[code](https://github.com/DerrickXuNu/MPDA)]
- **`ICRA 2023`** **Xu et al.** — Model-Agnostic Multi-Agent Perception Framework. `C` [[paper](https://arxiv.org/abs/2203.13168)] [[code](https://github.com/DerrickXuNu/model_anostic)]

#### 7.3 New domains: datasets, simulation to reality, and weather

- **`arXiv 2026`** **FlowAdapt** — Move What Matters: Parameter-Efficient Domain Adaptation via Optimal Transport Flow for Collaborative Perception. [[paper](https://arxiv.org/abs/2602.11565)]
- **`CVPR 2026`** **UMS** — Unsupervised Multi-agent and Single-agent Perception from Cooperative Views. `C` `F` [[paper](https://arxiv.org/abs/2604.05354)]
- **`ICRA 2026`** **Yang et al.** — Toward Robust Collaborative Perception under Adverse Weather Conditions via Dual-branch Network. `C` `F` [[paper](https://doi.org/10.1109/icra57385.2026.11696280)]
- **`AAAI 2025`** **CoDTS**: Enhancing Sparsely Supervised Collaborative Perception with a Dual Teacher-Student Framework. [[paper](https://arxiv.org/abs/2412.08344)] [[code](https://github.com/CatOneTwo/CoDTS)]
- **`IROS 2025`** **CooPre**: Cooperative Pretraining for V2X Cooperative Perception. `C` `F` [[paper](https://arxiv.org/abs/2408.11241)] [[code](https://github.com/uclamobility/CooPre)]
- **`AAAI 2025`** **CoPEFT**: Fast Adaptation Framework for Multi-Agent Collaborative Perception with Parameter-Efficient Fine-Tuning. [[paper](https://arxiv.org/abs/2502.10705)] [[code](https://github.com/fengxueguiren/CoPEFT)]
- **`TNNLS 2025`** **CUDA-X**: Unsupervised Domain-Adaptive Vehicle-to-Everything Collaboration via Knowledge Transfer and Alignment. [[paper](https://doi.org/10.1109/TNNLS.2025.3539358)]
- **`CVPR 2025`** **DOtA** — Learning to Detect Objects from Multi-Agent LiDAR Scans without Manual Labels. `C` `F` [[paper](https://arxiv.org/abs/2503.08421)] [[code](https://github.com/xmuqimingxia/DOtA)]
- **`AAAI 2025`** **DSRC**: Learning Density-Insensitive and Semantic-Aware Collaborative Representation Against Corruptions. `F` [[paper](https://arxiv.org/abs/2412.10739)] [[code](https://github.com/Terry9a/DSRC)]
- **`T-ITS 2025`** **Hu et al.** — Toward Full-Scene Domain Generalization in Multi-Agent Collaborative Bird's Eye View Segmentation for Connected and Autonomous Driving. [[paper](https://arxiv.org/abs/2311.16754)]
- **`ICRA 2025`** **V2X-DG**: Domain Generalization for Vehicle-to-Everything Cooperative Perception. [[paper](https://arxiv.org/abs/2503.15435)]
- **`ICRA 2025`** **V2X-DGW**: Domain Generalization for Multi-Agent Perception Under Adverse Weather Conditions. [[paper](https://arxiv.org/abs/2403.11371)] [[code](https://github.com/Baolu1998/V2X-DGW)]
- **`WACV 2024`** **MACP**: Efficient Model Adaptation for Cooperative Perception. `C` `F` [[paper](https://arxiv.org/abs/2310.16870)] [[code](https://github.com/PurdueDigitalTwin/MACP)]
- **`ICRA 2024`** **S2R-ViT** for Multi-Agent Cooperative Perception: Bridging the Gap from Simulation to Reality. [[paper](https://arxiv.org/abs/2307.07935)]
- **`ACM MM 2023`** **DUSA**: Decoupled Unsupervised Sim2Real Adaptation for Vehicle-to-Everything Collaborative Perception. [[paper](https://arxiv.org/abs/2310.08117)] [[code](https://github.com/refkxh/DUSA)]


<a name="evidence"></a>
### 🔬 §8 Evidence: How deep does the test go?

#### 8.1 Datasets, simulators, and benchmarks

- **`arXiv 2026`** **CMU-Drive** and V2V-VLA: Cooperative Multi-agent Unified Driving with Reasoning Benchmark and Vehicle-to-Vehicle Vision-Language-Action Models. `C` `F` [[paper](https://arxiv.org/abs/2608.07621)]
- **`CVPR 2025`** **V2X-R**: Cooperative LiDAR-4D Radar Fusion with Denoising Diffusion for 3D Object Detection. `C` `F` [[paper](https://arxiv.org/abs/2411.08402)] [[code](https://github.com/ylwhxht/V2X-R)]
- **`ICRA 2022`** **OPV2V**: An Open Benchmark Dataset and Fusion Pipeline for Perception with Vehicle-to-Vehicle Communication. `C` `F` [[paper](https://arxiv.org/abs/2109.07644)] [[code](https://github.com/DerrickXuNu/OpenCOOD)]

#### 8.2 What the experiments measure

- **`arXiv 2026`** **Liao** — Safety-Aligned 3D Object Detection: Single-Vehicle, Cooperative, and End-to-End Perspectives. `C` [[paper](https://arxiv.org/abs/2604.03325)]
- **`Sensors 2021`** **Schiegg et al.** — Collective Perception: A Safety Perspective. `C` `F` [[paper](https://doi.org/10.3390/s21010159)]

#### 8.3 Whether the test conditions resemble deployment

- **`arXiv 2026`** **Zhao et al.** — How Evaluation Choices Change the Measured Benefit of Cooperative Perception: Evidence from Three V2X Benchmarks. `C` `F` [[paper](https://arxiv.org/abs/2610.01010)]

<!-- PAPERS:END -->

<a name="datasets"></a>
## 🗃️ Datasets, Benchmarks, and Simulators

<div align="center">
  <img src="assets/dataset_timeline.png" alt="Cooperative datasets and benchmarks by year and by the highest task level they support." width="80%" />
  <p><em>Cooperative datasets and benchmarks by year of first public description and by the highest task level they support (Figure 16 of the survey).</em></p>
</div>

Rows are grouped by the highest task level a resource supports and ordered by year. **Link**: V2V vehicle to vehicle, V2I vehicle to infrastructure, V2X both, I2I between roadside units, UAV with aerial vehicles. **Sensors**: C camera, L LiDAR, R radar, O other. **Access** is the state recorded in the survey.

<!-- DATASETS:START -->

### Perception

| Year | Name | Type | Data | Link | Sensors | Tasks | Access | Paper |
|:---:|---|---|---|---|:---:|---|---|---|
| 2019 | **TruPercept** | Dataset | Sim. | V2V | CL | Det. | Public | [IV](https://arxiv.org/abs/1909.07867) |
| 2021 | **CODD** | Dataset | Sim. | V2V | L | Det., Track | Public | [RA-L](https://arxiv.org/abs/2112.09922) |
| 2021 | **COMAP** | Dataset | Sim. | V2V | CL | Det., Seg./occ. | Public | [ISPRS Archives](https://doi.org/10.5194/isprs-archives-XLIII-B2-2021-255-2021) |
| 2021 | **OPV2V** | Dataset | Sim. | V2V | CL | Det., Track, Seg./occ. | Public | [ICRA](https://arxiv.org/abs/2109.07644) |
| 2021 | **V2X-Sim 1.0** | Dataset | Sim. | V2V | L | Det. | Public | [NeurIPS](https://arxiv.org/abs/2111.00643) |
| 2022 | **CARLA-3D** | Dataset | Sim. | V2I | L | Det. | Not released | [T-ITS](https://arxiv.org/abs/2205.11849) |
| 2022 | **CoPerception-UAVs** | Dataset | Sim. | UAV | C | Det., Seg./occ. | Public | [NeurIPS](https://arxiv.org/abs/2209.12836) |
| 2022 | **DAIR-V2X** | Dataset | Real | V2I | CL | Det. | Public | [CVPR](https://doi.org/10.1109/CVPR52688.2022.02067) |
| 2022 | **DOLPHINS** | Dataset | Sim. | V2X | CL | Det. | On request | [ACCV](https://arxiv.org/abs/2207.07609) |
| 2022 | **V2X-Sim 2.0** | Dataset | Sim. | V2X | CLO | Det., Track, Seg./occ. | Public | [RA-L](https://arxiv.org/abs/2202.08449) |
| 2022 | **V2XSet** | Dataset | Sim. | V2X | CL | Det. | Public | [ECCV](https://doi.org/10.1007/978-3-031-19842-7_7) |
| 2023 | **CoPerception-UAVs+** | Dataset | Sim. | UAV | CO | Det. | Not released | [CVPR](https://arxiv.org/abs/2303.13560) |
| 2023 | **IRV2V** | Dataset | Sim. | V2V | CL | Det. | Public | [NeurIPS](https://arxiv.org/abs/2309.16940) |
| 2023 | **OPV2V+** | Dataset | Sim. | V2V | CO | Det. | Not released | [CVPR](https://arxiv.org/abs/2303.13560) |
| 2023 | **V2V4Real** | Dataset | Real | V2V | CL | Det., Track | Public | [CVPR](https://arxiv.org/abs/2303.07601) |
| 2023 | **V2X-Seq (SPD)** | Dataset | Real | V2I | CL | Det., Track | Public | [CVPR](https://arxiv.org/abs/2305.05938) |
| 2024 | **Adver-City** | Dataset | Sim. | V2X | CLO | Det., Track, Seg./occ. | Public | [ITSC](https://arxiv.org/abs/2410.06380) |
| 2024 | **CooTest** | Benchmark | Real | V2V | L | Det. | Public | [ISSTA](https://arxiv.org/abs/2408.16470) |
| 2024 | **DAIR-V2XReid** | Dataset | Real | V2I | C | Track | Public | [T-ITS](https://doi.org/10.1109/TITS.2024.3367723) |
| 2024 | **DSRC corruptions** | Benchmark | Sim. | V2V | L | Det. | Public | [AAAI](https://arxiv.org/abs/2412.10739) |
| 2024 | **HoloVIC** | Dataset | Real | V2I | CL | Det., Track | Not released | [CVPR](https://arxiv.org/abs/2403.02640) |
| 2024 | **InScope** | Dataset | Real | I2I | L | Det., Track | On request | [Inf. Fusion](https://arxiv.org/abs/2407.21581) |
| 2024 | **Multi-V2X** | Dataset | Sim. | V2X | CLO | Det., Track | Public | [arXiv](https://arxiv.org/abs/2409.04980) |
| 2024 | **OPV2V-H** | Dataset | Sim. | V2V | CLO | Det. | Public | [ICLR](https://arxiv.org/abs/2401.13964) |
| 2024 | **OPV2V-N** | Dataset | Sim. | V2V | C | Det., Seg./occ. | Not released | [NeurIPS](https://arxiv.org/abs/2405.16868) |
| 2024 | **OPV2V-w, V2XSet-w** | Benchmark | Sim. | V2V | L | Det. | Public | [ICRA](https://arxiv.org/abs/2403.11371) |
| 2024 | **OTVIC** | Dataset | Real | V2I | CL | Det. | Public | [IROS](https://doi.org/10.1109/IROS58592.2024.10802656) |
| 2024 | **RCooper** | Dataset | Real | I2I | CL | Det., Track | On request | [CVPR](https://arxiv.org/abs/2403.10145) |
| 2024 | **Semantic-OPV2V** | Dataset | Sim. | V2V | CL | Seg./occ. | Public | [CVPR](https://arxiv.org/abs/2402.07635) |
| 2024 | **TUMTraf V2X** | Dataset | Real | V2I | CL | Det., Track | Public | [CVPR](https://arxiv.org/abs/2403.01316) |
| 2024 | **UAV3D** | Benchmark | Sim. | UAV | C | Det., Track, Seg./occ. | Public | [NeurIPS](https://arxiv.org/abs/2410.11125) |
| 2024 | **V2U-COO** | Dataset | Sim. | UAV | C | Det. | Not released | [TGRS](https://arxiv.org/abs/2406.04647) |
| 2024 | **V2VSSC** | Dataset | Sim. | V2V | CL | Seg./occ. | Not released | [arXiv](https://arxiv.org/abs/2402.04671) |
| 2024 | **V2X-DSI** | Benchmark | Sim. | V2I | L | Det. | Not released | [IV](https://doi.org/10.1109/IV55156.2024.10588684) |
| 2024 | **V2X-R** | Dataset | Sim. | V2X | CLRO | Det. | Public | [CVPR](https://arxiv.org/abs/2411.08402) |
| 2024 | **V2X-Radar** | Dataset | Real | V2I | CLR | Det. | Public | [NeurIPS](https://arxiv.org/abs/2411.10962) |
| 2024 | **V2X-Real** | Dataset | Real | V2X, I2I | CL | Det. | Public | [ECCV](https://arxiv.org/abs/2403.16034) |
| 2024 | **WHALES** | Dataset | Sim. | V2X | CL | Det. | Public | [IROS](https://arxiv.org/abs/2411.13340) |
| 2025 | **Adver-City-R** | Dataset | Sim. | V2V | CLR | Det. | Public | [ICCVW](https://arxiv.org/abs/2508.13007) |
| 2025 | **AGC-Drive** | Dataset | Real | V2V | CL | Det. | Public | [NeurIPS](https://arxiv.org/abs/2506.16371) |
| 2025 | **AirCopBench** | Benchmark | Real + sim. | UAV | CL | QA | Public | [AAAI](https://arxiv.org/abs/2511.11025) |
| 2025 | **AirV2X-Perception** | Dataset | Sim. | V2X, UAV | CL | Det., Track, Seg./occ. | Public | [arXiv](https://arxiv.org/abs/2506.19283) |
| 2025 | **Co3SOP** | Dataset | Sim. | V2V | CL | Seg./occ. | Public | [ICRA](https://arxiv.org/abs/2506.17004) |
| 2025 | **CoInfra** | Dataset | Real | I2I | CL | Det. | Public | [arXiv](https://arxiv.org/abs/2507.02245) |
| 2025 | **CoRTSG** | Benchmark | Sim. | V2X | CLO | Det. | Public | [Accid. Anal. Prev.](https://doi.org/10.1016/j.aap.2025.108163) |
| 2025 | **CoVeRaP** | Dataset | Real | V2V | CRO | Det. | Public | [ICCCN](https://arxiv.org/abs/2508.16030) |
| 2025 | **Griffin** | Dataset | Sim. | UAV | CL | Det., Track, Seg./occ. | Public | [AAAI](https://arxiv.org/abs/2503.06983) |
| 2025 | **MACP (UAV)** | Dataset | Sim. | UAV | C | Det. | Not released | [IGARSS](https://doi.org/10.1109/IGARSS55030.2025.11242629) |
| 2025 | **Mixed Signals** | Dataset | Real | V2X | L | Det., Track | On request | [ICCV](https://arxiv.org/abs/2502.14156) |
| 2025 | **OPV2V-R** | Dataset | Sim. | V2V | CLR | Det. | Public | [ICCVW](https://arxiv.org/abs/2508.13007) |
| 2025 | **OPV2V-W, V2V4Real-W** | Benchmark | Sim. | V2V | L |  | Not released | [IROS](https://doi.org/10.1109/IROS60139.2025.11247380) |
| 2025 | **RCP-Bench** | Benchmark | Sim. | V2V | C | Det., Seg./occ. | Public | [CVPR](https://doi.org/10.1109/CVPR52734.2025.01112) |
| 2025 | **TruckV2X** | Dataset | Sim. | V2X | CL | Det., Track | Public | [RA-L](https://arxiv.org/abs/2507.09505) |
| 2025 | **UniOcc** | Benchmark | Sim. | V2V | C | Seg./occ. | Public | [ICCV](https://arxiv.org/abs/2503.24381) |
| 2025 | **UrbanIng-V2X** | Dataset | Real | V2X | CL | Det., Track | Public | [NeurIPS](https://arxiv.org/abs/2510.23478) |
| 2025 | **V2I-HD** | Benchmark | Real | V2I | C | Map | Public | [IV](https://arxiv.org/abs/2503.23963) |
| 2025 | **V2VDet** | Dataset | Sim. | V2V | CLRO | Det. | Public | [AAAI](https://arxiv.org/abs/2511.14247) |
| 2025 | **V2X-ReaLO** | Benchmark | Real | V2X, I2I | L | Det. | Not released | [arXiv](https://arxiv.org/abs/2503.10034) |
| 2026 | **ConVeX** | Dataset | Sim. | V2X | CLO | Det., Track | Public | [IEEE Data Descr.](https://doi.org/10.1109/IEEEDATA.2026.3706437) |
| 2026 | **InfraOcc** | Benchmark | Real | I2I | CL | Seg./occ. | Not released | [arXiv](https://arxiv.org/abs/2608.30657) |
| 2026 | **Inter-3D VQA** | Benchmark | Real | I2I | CL | QA | On request | [arXiv](https://arxiv.org/abs/2608.28762) |
| 2026 | **MDMOT** | Benchmark | Real | UAV | C | Track | Not released | [ECCV](https://doi.org/10.1007/978-3-032-37335-9_33) |
| 2026 | **OPV2V-Air** | Dataset | Sim. | V2V, UAV | CLO | Det. | Not released | [arXiv](https://arxiv.org/abs/2603.13919v1) |
| 2026 | **RESOLVE** | Dataset | Real | I2I | CL | Det., Track | On request | [ECCV](https://arxiv.org/abs/2606.31895) |
| 2026 | **SimBEV2X** | Dataset | Sim. | V2X | CLRO | Det., Track, Seg./occ. | Public | [arXiv](https://arxiv.org/abs/2607.23910) |
| 2026 | **SV2V-RSim** | Dataset | Sim. | V2V | CL | Det., Seg./occ. | Not released | [arXiv](https://arxiv.org/abs/2609.32863) |
| 2026 | **V2U4Real** | Dataset | Real | UAV | CL | Det., Track | Public | [CVPR](https://arxiv.org/abs/2603.25275) |
| 2026 | **VVSim** | Dataset | Sim. | V2V, UAV | CL | Det., Track | Public | [ECCV](https://doi.org/10.1007/978-3-032-37356-4_32) |


### Perception and prediction

| Year | Name | Type | Data | Link | Sensors | Tasks | Access | Paper |
|:---:|---|---|---|---|:---:|---|---|---|
| 2023 | **DeepAccident** | Dataset | Sim. | V2X | CL | Det., Track, Seg./occ., Pred. | Public | [AAAI](https://arxiv.org/abs/2304.01168) |
| 2023 | **V2X-Seq (TFD)** | Dataset | Real | V2I | CL | Pred. | Public | [CVPR](https://arxiv.org/abs/2305.05938) |
| 2023 | **V2X-Traj** | Dataset | Real | V2X | CL | Pred. | Public | [NeurIPS](https://arxiv.org/abs/2311.00371) |
| 2024 | **V2XPnP-Seq** | Dataset | Real | V2X, I2I | CL | Det., Track, Pred. | Public | [ICCV](https://arxiv.org/abs/2412.01812) |
| 2025 | **CAMNet** | Dataset | Real | V2I | O | Pred. | Not released | [CCNC](https://arxiv.org/abs/2510.12703) |
| 2026 | **CooperScene** | Dataset | Real | V2X | CL | Det., Track, Pred. | Public | [ECCV](https://arxiv.org/abs/2606.31219) |


### Open-loop planning and question answering

| Year | Name | Type | Data | Link | Sensors | Tasks | Access | Paper |
|:---:|---|---|---|---|:---:|---|---|---|
| 2025 | **M3CAD** | Dataset | Sim. | V2V | CLO | Det., Track, Seg./occ., Map, Pred., Open-loop plan | Public | [ICRA](https://arxiv.org/abs/2505.06746) |
| 2025 | **V2V-GoT-QA** | Benchmark | Real | V2V | L | Det., Pred., Open-loop plan, QA | Public | [ICRA](https://arxiv.org/abs/2509.18053) |
| 2025 | **V2V-QA** | Benchmark | Real | V2V | L | Det., Open-loop plan, QA | Public | [ICRA](https://arxiv.org/abs/2502.09980) |
| 2026 | **CoVLM-Bench** | Benchmark | Real | V2I | C | Pred., Open-loop plan, QA | Not released | [arXiv](https://arxiv.org/abs/2609.35823) |
| 2026 | **D2-V2X** | Benchmark | Real | V2I | CL | Det., Open-loop plan, QA | Public | [arXiv](https://arxiv.org/abs/2605.24098) |
| 2026 | **V2X-QA** | Benchmark | Real | V2I | C | Pred., Open-loop plan, QA | Public | [arXiv](https://arxiv.org/abs/2604.02710) |
| 2026 | **VIPS** | Benchmark | Real + sim. | V2I | C | Det., Map, Open-loop plan | Public | [ECCV](https://arxiv.org/abs/2609.02462) |


### Closed-loop driving

| Year | Name | Type | Data | Link | Sensors | Tasks | Access | Paper |
|:---:|---|---|---|---|:---:|---|---|---|
| 2025 | **InterDrive** | Benchmark | Sim. | V2V | CL | Closed loop | Public | [ICCV](https://arxiv.org/abs/2503.08683) |
| 2026 | **CMU-Drive** | Benchmark | Sim. | V2V | CO | Closed loop | Not released | [arXiv](https://arxiv.org/abs/2608.07621) |
| 2026 | **LANTERN** | Benchmark | Sim. | other | CL | Closed loop | Public | [arXiv](https://arxiv.org/abs/2609.06368) |
| 2026 | **MDrive** | Benchmark | Sim. | V2X | CL | Det., Open-loop plan, Closed loop | Public | [arXiv](https://arxiv.org/abs/2605.10904) |
| 2026 | **V2XBench** | Benchmark | Sim. | V2I | CLO | Det., Open-loop plan, Closed loop | Not released | [arXiv](https://arxiv.org/abs/2608.21032) |


### Simulators

| Year | Name | Type | Data | Link | Sensors | Tasks | Access | Paper |
|:---:|---|---|---|---|:---:|---|---|---|
| 2022 | **CARMA environment** | Co-simulator | Sim. | V2X | L | Det. | Not released | [arXiv](https://arxiv.org/abs/2208.02792) |
| 2023 | **AVstack** | Simulator | Sim. | V2X, UAV | CLRO | Det., Track, Seg./occ. | Public | [arXiv](https://arxiv.org/abs/2312.04970) |
| 2024 | **ms-van3t-CARLA** | Co-simulator | Sim. | V2V | CL | Det., Track | Public | [WONS](https://doi.org/10.23919/WONS60642.2024.10449533) |
| 2025 | **CDA-SimBoost** | Simulator | Sim. | V2I, I2I | CLR | Det. | Public | [ITSC](https://arxiv.org/abs/2507.19707) |
| 2026 | **CARLA-Air** | Simulator | Sim. | UAV | CLRO | Seg./occ. | Public | [arXiv](https://arxiv.org/abs/2603.28032) |
| 2021 | **OpenCDA** | Co-simulator | Sim. | V2X | CLO | Det., Seg./occ., Closed loop | Public | [ITSC](https://arxiv.org/abs/2107.06260) |
| 2022 | **AutoCastSim** | Simulator | Sim. | V2V | CL | Closed loop | Public | [CVPR](https://arxiv.org/abs/2205.02222) |
| 2024 | **CAVISE** | Co-simulator | Sim. | V2V | C | Det., Closed loop | Public | [IEEE Access](https://doi.org/10.1109/ACCESS.2024.3380369) |
| 2024 | **EI-Drive** | Simulator | Sim. | V2X | CLO | Det., Closed loop | Public | [IoT-J](https://arxiv.org/abs/2412.09782) |
| 2024 | **V2Xverse** | Simulator | Sim. | V2X | CL | Det., Open-loop plan, Closed loop | Public | [TPAMI](https://arxiv.org/abs/2404.09496) |
| 2025 | **eCAV** | Simulator | Sim. | other | CLO | Closed loop | Not released | [arXiv](https://arxiv.org/abs/2506.16535) |
| 2025 | **TalkingVehiclesGym** | Simulator | Sim. | V2V | L | Closed loop | Public | [AAMAS](https://arxiv.org/abs/2505.18334) |
| 2026 | **CADET** | Co-simulator | Sim. | V2X | C | Det., Closed loop | Public | [ICRA](https://arxiv.org/abs/2606.04072) |

<!-- DATASETS:END -->

<a name="related-surveys"></a>
## 📚 Related Surveys

- **`COMST 2026`** A Survey on Deep Multi-Task Learning in Connected Autonomous Vehicles. [[paper](https://arxiv.org/abs/2508.00917)]
- **`T-ITS 2026`** A Systematic Literature Review on Vehicular Collaborative Perception—A Computer Vision Perspective. [[paper](https://arxiv.org/abs/2504.04631)]
- **`COMST 2026`** Cooperative Safety Intelligence over V2X Networks: A Survey. [[paper](https://arxiv.org/abs/2512.00490)]
- **`arXiv 2026`** Multi-Agent Embodied Autonomous Driving (MAEAD): From V2X Information Exchange to Shared World Models. [[paper](https://arxiv.org/abs/2606.13840)]
- **`IEEE Sens. J. 2025`** Collaborative Perception Datasets for Autonomous Driving: A Review. [[paper](https://arxiv.org/abs/2504.12696)]
- **`EMNLP Findings 2025`** Multi-Agent Autonomous Driving Systems with Large Language Models: A Survey of Recent Advances, Resources, and Future Directions. [[paper](https://arxiv.org/abs/2502.16804)]
- **`Proc. IEEE 2025`** Vehicle-to-everything cooperative perception for autonomous driving. [[paper](https://doi.org/10.1109/JPROC.2025.3600903)]
- **`arXiv 2025`** Wireless Communication as an Information Sensor for Multi-agent Cooperative Perception: A Survey. [[paper](https://arxiv.org/abs/2505.00747)]
- **`T-ITS 2024`** A Survey and Framework of Cooperative Perception: From Heterogeneous Singleton to Hierarchical Cooperation. [[paper](https://arxiv.org/abs/2208.10590)]
- **`IV 2024`** A Survey on Intermediate Fusion Methods for Collaborative Perception Categorized by Real World Challenges. [[paper](https://arxiv.org/abs/2404.16139)]
- **`IV 2024`** Collaborative Perception Datasets in Autonomous Driving: A Survey. [[paper](https://arxiv.org/abs/2404.14022)]
- **`ITS Mag. 2023`** Collaborative Perception in Autonomous Driving: Methods, Datasets, and Challenges. [[paper](https://doi.org/10.1109/MITS.2023.3298534)]
- **`arXiv 2023`** Towards Vehicle-to-everything Autonomous Driving: A Survey on Collaborative Perception. [[paper](https://arxiv.org/abs/2308.16714)]
- **`CCSICC 2022`** Collaborative Perception for Autonomous Driving: Current Status and Future Trend. [[paper](https://arxiv.org/abs/2208.10371)]

<a name="contributing"></a>
## 🤝 Contributing

Suggestions and corrections are welcome. To add a paper, open an issue with its link, or open a pull request that adds one row to `data/papers.csv` and then runs `python scripts/build_readme.py`, which rebuilds this page. Please keep to the scope of the survey: cooperation among vehicles, roadside units, and aerial vehicles for perception, prediction, and planning.

<a name="citation"></a>
## 🏷️ Citation

If this repository helps your research, please cite the survey:

```bibtex
@article{yang2026closing,
  title={Closing Information Gaps in Autonomous Driving: A Survey of Collaborative Perception, Prediction, and Planning},
  author={Yang, Kang and Liu, Yuxuan and Bu, Tianci and Wang, Yongcai},
  journal={arXiv preprint},
  year={2026}
}
```

<a name="contact"></a>
## 📬 Contact

For questions about the survey or the paper list, please open a GitHub issue or contact [Kang Yang](mailto:y1127238112@gmail.com).

## 🌟 Star History

[![Star History Chart](https://api.star-history.com/svg?repos=sidiangongyuan/Awesome-Collaborative-Driving&type=date&legend=top-left)](https://www.star-history.com/#sidiangongyuan/Awesome-Collaborative-Driving&type=date&legend=top-left)

## 🔰 License

The repository is released under the [MIT License](LICENSE). The figures come from the survey.
