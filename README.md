# CCS 2025 Accepted Papers

> **Total papers: 316** | 
> Sessions: 12 | 
> Generated from [ACM CCS 2025 Proceedings](https://dl.acm.org/doi/proceedings/10.1145/3719027)

> Unique sub-areas: 307

---



## Table of Contents

- [Applied Cryptography (60)](#applied-cryptography)
- [Machine Learning and Security (54)](#machine-learning-and-security)
- [Software Security (42)](#software-security)
- [Security Usability and Measurement (32)](#security-usability-and-measurement)
- [Privacy and Anonymity (28)](#privacy-and-anonymity)
- [Hardware, Side Channels, and Cyber Physical Systems (26)](#hardware,-side-channels,-and-cyber-physical-systems)
- [Network Security (20)](#network-security)
- [Blockchain and Distributed Systems (16)](#blockchain-and-distributed-systems)
- [Formal Methods and Programming Languages (16)](#formal-methods-and-programming-languages)
- [Web Security (16)](#web-security)
- [LLMs and Web Security (3)](#llms-and-web-security)
- [Usability, Blockchain and Machine Learning (3)](#usability,-blockchain-and-machine-learning)

---
<details>
<summary>CCS 2025 Paper Scraper & Classifier (click to expand)</summary>

## CCS 2025 Paper Scraper & Classifier

Semi-automatic scraper for ACM CCS 2025 proceedings (316 papers).

### Setup

```bash
pip install -r requirements.txt
playwright install chromium
cp env.example .env  # then edit .env with your DeepSeek API key
```

### Usage

```bash
python main.py                  # Full pipeline (scrape + classify + output)
python main.py --scrape-only    # Only scrape
python main.py --classify-only  # Only classify (from cache)
python main.py --output-only    # Only generate MD (from cache)
```

### How it works

1. Opens a Chromium browser → user completes Cloudflare Turnstile manually
2. Extracts session structure and paper DOIs from the proceedings page
3. Visits each paper detail page to fetch title + abstract
4. Classifies papers into fine-grained sub-areas using DeepSeek API
5. Generates organized Markdown output

### Output

See [output/CCS2025.md](output/CCS2025.md) for the full categorized paper list (316 papers, 12 sessions).

</details>




## Applied Cryptography

*60 papers*

| Paper | Sub-area |
|-------|----------|
| [KZH-Fold: Accountable Voting from Sublinear Accumulation](https://dl.acm.org/doi/10.1145/3719027.3744796) | Accountable Voting |
| [Security Analysis of Privately Verifiable Privacy Pass](https://dl.acm.org/doi/10.1145/3719027.3765172) | Anonymous Authentication |
| [Generic Anonymity Wrapper for Messaging Protocols](https://dl.acm.org/doi/10.1145/3719027.3765186) | Anonymous Communication |
| [Revisiting Keyed-Verification Anonymous Credentials](https://dl.acm.org/doi/10.1145/3719027.3765163) | Anonymous Credentials |
| [SyRA: Sybil-Resilient Anonymous Signatures with Applications to Decentralized Identity](https://dl.acm.org/doi/10.1145/3719027.3744806) | Anonymous Signatures |
| [The OCH Authenticated Encryption Scheme](https://dl.acm.org/doi/10.1145/3719027.3765224) | Authenticated Encryption |
| [May the Force Not Be With You: Brute-Force Resistant Biometric Authentication and Key Reconstruction](https://dl.acm.org/doi/10.1145/3719027.3744886) | Biometric Authentication |
| [Fuzzy Extractors are Practical: Cryptographic Strength Key Derivation from the Iris](https://dl.acm.org/doi/10.1145/3719027.3765098) | Biometric Key Derivation |
| [Practical TFHE Ciphertext Sanitization for Oblivious Circuit Evaluation](https://dl.acm.org/doi/10.1145/3719027.3765231) | Ciphertext Sanitization for Oblivious Computation |
| [Breaking and Fixing Content-Defined Chunking](https://dl.acm.org/doi/10.1145/3719027.3744870) | Cryptanalysis of Deduplication |
| [Probabilistic Skipping-Based Data Structures with Robust Efficiency Guarantees](https://dl.acm.org/doi/10.1145/3719027.3765149) | Data Structure Security |
| [End-to-End Encrypted Git Services](https://dl.acm.org/doi/10.1145/3719027.3744815) | Encrypted Git Services |
| [Lodia: Towards Optimal Sparse Matrix-Vector Multiplication for Batched Fully Homomorphic Encryption](https://dl.acm.org/doi/10.1145/3719027.3765025) | FHE Sparse Matrix Computation |
| [Grafting: Decoupled Scale Factors and Modulus in RNS-CKKS](https://dl.acm.org/doi/10.1145/3719027.3765083) | Fully Homomorphic Encryption |
| [Leveraging Discrete CKKS to Bootstrap in High Precision](https://dl.acm.org/doi/10.1145/3719027.3765080) | Fully Homomorphic Encryption |
| [Distance-Aware OT with Application to Fuzzy PSI](https://dl.acm.org/doi/10.1145/3719027.3744857) | Fuzzy Private Set Intersection |
| [Toss: Garbled PIR from Table-Only Stacking](https://dl.acm.org/doi/10.1145/3719027.3744831) | Garbled Private Information Retrieval |
| [Fast Homomorphic Evaluation of LWR-based PRFs](https://dl.acm.org/doi/10.1145/3719027.3765177) | Homomorphic Encryption |
| [Refined TFHE Leveled Homomorphic Evaluation and Its Application](https://dl.acm.org/doi/10.1145/3719027.3744873) | Homomorphic Encryption |
| [Surpassing the Word Size Limitation of TFHE with Noise Calibration](https://dl.acm.org/doi/10.1145/3719027.3744808) | Homomorphic Encryption |
| [Fast Amortized Bootstrapping with Small Keys and Polynomial Noise Overhead](https://dl.acm.org/doi/10.1145/3719027.3765181) | Homomorphic Encryption Bootstrapping |
| [IND-CPA-D of Relaxed Functional Bootstrapping: A New Attack, A General Fix, and A Stronger Model](https://dl.acm.org/doi/10.1145/3719027.3765170) | Homomorphic Encryption Security |
| [New Permutation Decomposition Techniques for Efficient Homomorphic Permutation](https://dl.acm.org/doi/10.1145/3719027.3765078) | Homomorphic Permutation |
| [CuKEM: A Concise and Unified Hybrid Key Encapsulation Mechanism](https://dl.acm.org/doi/10.1145/3719027.3744863) | Hybrid Key Encapsulation |
| [Multi-Party Private Set Operations from Predicative Zero-Sharing](https://dl.acm.org/doi/10.1145/3719027.3765234) | Multi-Party Private Set Operations |
| [Pool: A Practical OT-based OPRF from Learning with Rounding](https://dl.acm.org/doi/10.1145/3719027.3765054) | Oblivious Pseudorandom Function |
| [MegaBlocks: Breaking the Logarithmic I/O-Overhead Barrier for Oblivious RAM](https://dl.acm.org/doi/10.1145/3719027.3765159) | Oblivious RAM |
| [From OT to OLE with Subquadratic Communication](https://dl.acm.org/doi/10.1145/3719027.3765225) | Oblivious Transfer Extension |
| [Updatable aPAKE: Security Against Bulk Precomputation Attacks](https://dl.acm.org/doi/10.1145/3719027.3765155) | Password-Authenticated Key Exchange |
| [ML-Cube: Accelerating Module-Lattice-Based Cryptography using Machine Learning Accelerators with a Memory-Less Design](https://dl.acm.org/doi/10.1145/3719027.3765130) | Post-Quantum Cryptography |
| [Subversion-resilient Key-exchange in the Post-quantum World](https://dl.acm.org/doi/10.1145/3719027.3765165) | Post-Quantum Cryptography |
| [Post-Quantum Threshold Ring Signature Applications from VOLE-in-the-Head](https://dl.acm.org/doi/10.1145/3719027.3744854) | Post-Quantum Threshold Ring Signatures |
| [Panther: Private Approximate Nearest Neighbor Search in the Single Server Setting](https://dl.acm.org/doi/10.1145/3719027.3765190) | Private Approximate Nearest Neighbor Search |
| [ShiftPIR: An Efficient PIR System with Gravity Shifting from Client to Server](https://dl.acm.org/doi/10.1145/3719027.3765153) | Private Information Retrieval |
| [Efficient Fuzzy PSI Based on Prefix Representation](https://dl.acm.org/doi/10.1145/3719027.3765203) | Private Set Intersection |
| [PULSE: Parallel Private Set Union for Large-Scale Entities](https://dl.acm.org/doi/10.1145/3719027.3765108) | Private Set Union |
| [QV-net: Decentralized Self-Tallying Quadratic Voting with Maximal Ballot Secrecy](https://dl.acm.org/doi/10.1145/3719027.3744810) | Quadratic Voting |
| [Differentially Private Access in Encrypted Search: Achieving Privacy at a Small Cost?](https://dl.acm.org/doi/10.1145/3719027.3765038) | Searchable Encryption |
| [How to Recover a Cryptographic Secret From the Cloud](https://dl.acm.org/doi/10.1145/3719027.3765127) | Secret Sharing |
| [Armadillo: Robust Single-Server Secure Aggregation for Federated Learning with Input Validation](https://dl.acm.org/doi/10.1145/3719027.3765216) | Secure Aggregation for Federated Learning |
| [RingSG: Optimal Secure Vertex-Centric Computation for Collaborative Graph Processing](https://dl.acm.org/doi/10.1145/3719027.3744824) | Secure Graph Processing |
| [Gibbon: Faster Secure Two-party Training of Gradient Boosting Decision Tree](https://dl.acm.org/doi/10.1145/3719027.3744866) | Secure MPC for ML Training |
| [Encrypted Matrix-Vector Products from Secret Dual Codes](https://dl.acm.org/doi/10.1145/3719027.3765194) | Secure Matrix Computation |
| [Interoperable Symmetric Message Franking](https://dl.acm.org/doi/10.1145/3719027.3744864) | Secure Messaging |
| [AD-MPC: Asynchronous Dynamic MPC with Guaranteed Output Delivery](https://dl.acm.org/doi/10.1145/3719027.3765166) | Secure Multi-Party Computation |
| [Velox: Scalable Fair Asynchronous MPC from Lightweight Cryptography](https://dl.acm.org/doi/10.1145/3719027.3765114) | Secure Multi-Party Computation |
| [Secure Noise Sampling for Differentially Private Collaborative Learning](https://dl.acm.org/doi/10.1145/3719027.3744834) | Secure Multi-Party Computation for Differential Privacy |
| [Separating Broadcast from Cheater Identification](https://dl.acm.org/doi/10.1145/3719027.3765041) | Secure Multiparty Computation with Identifiable Abort |
| [Correlation-Aware Secure Sorting and Permutation for Iterative Two-Party Graph Analysis](https://dl.acm.org/doi/10.1145/3719027.3765050) | Secure Two-Party Graph Analysis |
| [Silent Threshold Traitor Tracing & Enhancing Mempool Privacy](https://dl.acm.org/doi/10.1145/3719027.3765099) | Threshold Cryptography |
| [Trout: Two-Round Threshold ECDSA from Class Groups](https://dl.acm.org/doi/10.1145/3719027.3765192) | Threshold ECDSA |
| [CCA-Secure Traceable Threshold (ID-based) Encryption and Application](https://dl.acm.org/doi/10.1145/3719027.3744876) | Threshold Encryption |
| [High-Throughput Universally Composable Threshold FHE Decryption](https://dl.acm.org/doi/10.1145/3719027.3744884) | Threshold FHE |
| [Threshold ECDSA in Two Rounds](https://dl.acm.org/doi/10.1145/3719027.3765176) | Threshold Signatures |
| [Committed Vector Oblivious Linear Evaluation and Its Applications](https://dl.acm.org/doi/10.1145/3719027.3744887) | Vector Oblivious Linear Evaluation |
| [Towards Verifiable FHE in Practice: Proving Correct Execution of TFHE's Bootstrapping using plonky2](https://dl.acm.org/doi/10.1145/3719027.3765097) | Verifiable Computation |
| [Phalanx: An FHE-Friendly SNARK for Verifiable Computation on Encrypted Data](https://dl.acm.org/doi/10.1145/3719027.3765226) | Verifiable Computation on Encrypted Data |
| [Zero-Knowledge AI Inference with High Precision](https://dl.acm.org/doi/10.1145/3719027.3765056) | Zero-Knowledge AI Inference |
| [Founding Zero-Knowledge Proof of Training on Optimum Vicinity](https://dl.acm.org/doi/10.1145/3719027.3744862) | Zero-Knowledge Proofs |
| [Practical Zero-Knowledge PIOP for Maliciously Secure Multiparty Homomorphic Encryption](https://dl.acm.org/doi/10.1145/3719027.3765229) | Zero-Knowledge Proofs for Multiparty Homomorphic Encryption |

---

## Machine Learning and Security

*54 papers*

| Paper | Sub-area |
|-------|----------|
| [Deep Learning from Imperfectly Labeled Malware Data](https://dl.acm.org/doi/10.1145/3719027.3765197) | AI for Security: Malware Detection |
| [What Lurks Within? Concept Auditing for Shared Diffusion Models at Scale](https://dl.acm.org/doi/10.1145/3719027.3765052) | AI for Security: Model Auditing |
| [Provable Repair of Deep Neural Network Defects by Preimage Synthesis and Property Refinement](https://dl.acm.org/doi/10.1145/3719027.3765057) | AI for Security: Neural Network Repair |
| [Removal Attack and Defense on AI-generated Content Latent-based Watermarking](https://dl.acm.org/doi/10.1145/3719027.3765175) | AIGC Watermarking |
| [Busting the Paper Ballot: Voting Meets Adversarial Machine Learning](https://dl.acm.org/doi/10.1145/3719027.3744882) | Adversarial Attacks on Voting |
| [Adversarial Observations in Weather Forecasting](https://dl.acm.org/doi/10.1145/3719027.3765076) | Adversarial Attacks on Weather Models |
| [Evaluating the Robustness of a Production Malware Detection System to Transferable Adversarial Attacks](https://dl.acm.org/doi/10.1145/3719027.3765118) | Adversarial Machine Learning: Evasion Attacks |
| [Combating Concept Drift with Explanatory Detection and Adaptation for Android Malware Classification](https://dl.acm.org/doi/10.1145/3719027.3744792) | Android Malware Drift Adaptation |
| [DivTrackee versus DynTracker: Promoting Diversity in Anti-Facial Recognition against Dynamic FR Strategy](https://dl.acm.org/doi/10.1145/3719027.3744867) | Anti-Facial Recognition |
| [PoisonSpot: Precise Spotting of Clean-Label Backdoors via Fine-Grained Training Provenance Tracking](https://dl.acm.org/doi/10.1145/3719027.3744802) | Backdoor Detection |
| [Towards Backdoor Stealthiness in Model Parameter Space](https://dl.acm.org/doi/10.1145/3719027.3744846) | Backdoor Stealthiness |
| [A Practical and Secure Byzantine Robust Aggregator](https://dl.acm.org/doi/10.1145/3719027.3744851) | Byzantine Robust Aggregation |
| [DPImageBench: A Unified Benchmark for Differentially Private Image Synthesis](https://dl.acm.org/doi/10.1145/3719027.3765045) | Differential Privacy: Image Synthesis |
| [PLRV-O: Advancing Differentially Private Deep Learning via Privacy Loss Random Variable Optimization](https://dl.acm.org/doi/10.1145/3719027.3765151) | Differentially Private Deep Learning |
| [Unmask Tampering: Efficient Document Tampering Localization under Recapturing Attacks with Real Distortion Knowledge](https://dl.acm.org/doi/10.1145/3719027.3744809) | Document Tampering Localization |
| [Training Robust Classifiers for Classifying Encrypted Traffic under Dynamic Network Conditions](https://dl.acm.org/doi/10.1145/3719027.3765073) | Encrypted Traffic Classification |
| [Sylva: Tailoring Personalized Adversarial Defense in Pre-trained Models via Collaborative Fine-tuning](https://dl.acm.org/doi/10.1145/3719027.3744805) | Federated Adversarial Training |
| [FilterFL: Knowledge Filtering-based Data-Free Backdoor Defense for Federated Learning](https://dl.acm.org/doi/10.1145/3719027.3744883) | Federated Learning Backdoor Defense |
| [Safeguarding Graph Neural Networks against Topology Inference Attacks](https://dl.acm.org/doi/10.1145/3719027.3765173) | GNN Privacy |
| [What's Pulling the Strings? Evaluating Integrity and Attribution in AI Training and Inference through Concept Shift](https://dl.acm.org/doi/10.1145/3719027.3744868) | Integrity Threat Detection |
| [AgentSentinel: An End-to-End and Real-Time Security Defense Framework for Computer-Use Agents](https://dl.acm.org/doi/10.1145/3719027.3765064) | LLM Agent Security |
| [Differentiation-Based Extraction of Proprietary Data from Fine-Tuned LLMs](https://dl.acm.org/doi/10.1145/3719027.3744856) | LLM Data Extraction |
| [Prompt Inference Attack on Distributed Large Language Model Inference Frameworks](https://dl.acm.org/doi/10.1145/3719027.3744820) | LLM Privacy Attack |
| [SecAlign: Defending Against Prompt Injection with Preference Optimization](https://dl.acm.org/doi/10.1145/3719027.3744836) | LLM Prompt Injection Defense |
| [You Can't Steal Nothing: Mitigating Prompt Leakages in LLMs via System Vectors](https://dl.acm.org/doi/10.1145/3719027.3765124) | LLM Prompt Leakage |
| [SafeGuider: Robust and Practical Content Safety Control for Text-to-Image Models](https://dl.acm.org/doi/10.1145/3719027.3744835) | LLM Safety for Text-to-Image |
| [FlippedRAG: Black-Box Opinion Manipulation Adversarial Attacks to Retrieval-Augmented Generation Models](https://dl.acm.org/doi/10.1145/3719027.3765023) | LLM Security: Adversarial Attacks |
| [Cascading Adversarial Bias from Injection to Distillation in Language Models](https://dl.acm.org/doi/10.1145/3719027.3765122) | LLM Security: Data Poisoning |
| [PreferCare: Preference Dataset Copyright Protection in LLM Alignment by Watermark Injection and Verification](https://dl.acm.org/doi/10.1145/3719027.3765223) | LLM Security: Dataset Copyright Protection |
| [Here Comes the AI Worm: Preventing the Propagation of Adversarial Self-Replicating Prompts Within GenAI Ecosystems](https://dl.acm.org/doi/10.1145/3719027.3765196) | LLM Security: Prompt Injection |
| [GASLITEing the Retrieval: Exploring Vulnerabilities in Dense Embedding-based Search](https://dl.acm.org/doi/10.1145/3719027.3765095) | LLM Security: Retrieval-Augmented Generation |
| [RAG-WM: An Efficient Black-Box Watermarking Approach for Retrieval-Augmented Generation of Large Language Models](https://dl.acm.org/doi/10.1145/3719027.3744813) | LLM Watermarking |
| [Sentry: Authenticating Machine Learning Artifacts on the Fly](https://dl.acm.org/doi/10.1145/3719027.3765070) | ML Artifact Authentication |
| [Prototype Surgery: Tailoring Neural Prototypes via Soft Labels for Efficient Machine Unlearning](https://dl.acm.org/doi/10.1145/3719027.3744827) | Machine Unlearning |
| [Rethinking Machine Unlearning in Image Generation Models](https://dl.acm.org/doi/10.1145/3719027.3744793) | Machine Unlearning |
| [Membership Inference Attacks as Privacy Tools: Reliability, Disparity and Ensemble](https://dl.acm.org/doi/10.1145/3719027.3744818) | Membership Inference Attacks |
| [Exact Robustness Certification of k-Nearest Neighbors](https://dl.acm.org/doi/10.1145/3719027.3765140) | Model Robustness Certification |
| [MM4flow: A Pre-trained Multi-modal Model for Versatile Network Traffic Analysis](https://dl.acm.org/doi/10.1145/3719027.3744804) | Network Traffic Analysis |
| [VillainNet: Targeted Poisoning Attacks Against SuperNets Along the Accuracy-Latency Pareto Frontier](https://dl.acm.org/doi/10.1145/3719027.3765185) | Poisoning Attacks on SuperNets |
| [On the Feasibility of Poisoning Text-to-Image AI Models via Adversarial Mislabeling](https://dl.acm.org/doi/10.1145/3719027.3744845) | Poisoning Attacks on Text-to-Image |
| [The Phantom Menace in Crypto-Based PET-Hardened Deep Learning Models: Invisible Configuration-Induced Attacks](https://dl.acm.org/doi/10.1145/3719027.3765107) | Privacy-Preserving ML: Configuration Attacks |
| [WPC: Weight Plaintext Compression for CNN Inference based on RNS-CKKS](https://dl.acm.org/doi/10.1145/3719027.3765022) | Privacy-Preserving ML: Homomorphic Encryption |
| [SCOPE: Expanding Client-Side Post-Processing for Efficient Privacy-Preserving Model Inference](https://dl.acm.org/doi/10.1145/3719027.3765228) | Privacy-Preserving ML: Secure Inference |
| [Mosformer: Maliciously Secure Three-Party Inference Framework for Large Transformers](https://dl.acm.org/doi/10.1145/3719027.3765028) | Privacy-Preserving ML: Secure MPC |
| [Slot: Provenance-Driven APT Detection through Graph Reinforcement Learning](https://dl.acm.org/doi/10.1145/3719027.3744788) | Provenance Graph APT Detection |
| [ImportSnare: Directed 'Code Manual' Hijacking in Retrieval-Augmented Code Generation](https://dl.acm.org/doi/10.1145/3719027.3765161) | RAG Code Generation Attacks |
| [CryptGNN: Enabling Secure Inference for Graph Neural Networks](https://dl.acm.org/doi/10.1145/3719027.3765232) | Secure Graph Neural Network Inference |
| [Co-Prime: A Co-design Framework for Privacy Preserving Machine Learning on FPGA](https://dl.acm.org/doi/10.1145/3719027.3765090) | Secure Multi-Party Computation for ML |
| [MoEcho: Exploiting Side-Channel Attacks to Compromise User Privacy in Mixture-of-Experts LLMs](https://dl.acm.org/doi/10.1145/3719027.3765174) | Side-Channel Attacks on LLMs |
| [Split Unlearning](https://dl.acm.org/doi/10.1145/3719027.3744787) | Split Learning Unlearning |
| [TensorShield: Safeguarding On-Device Inference by Shielding Critical DNN Tensors with TEE](https://dl.acm.org/doi/10.1145/3719027.3744798) | TEE for Model Protection |
| [One Surrogate to Fool Them All: Universal, Transferable, and Targeted Adversarial Attacks with CLIP](https://dl.acm.org/doi/10.1145/3719027.3744859) | Transferable Adversarial Attacks |
| [Harnessing Vital Sign Vibration Harmonics for Effortless and Inbuilt XR User Authentication](https://dl.acm.org/doi/10.1145/3719027.3765060) | XR User Authentication |
| [ZORRO: Zero-Knowledge Robustness and Privacy for Split Learning](https://dl.acm.org/doi/10.1145/3719027.3765160) | Zero-Knowledge Split Learning |

---

## Software Security

*42 papers*

| Paper | Sub-area |
|-------|----------|
| [BadAML: Exploiting Legacy Firmware Interfaces to Compromise Confidential Virtual Machines](https://dl.acm.org/doi/10.1145/3719027.3765123) | ACPI Firmware Attacks |
| [Intent-aware Fuzzing for Android Hardened Application](https://dl.acm.org/doi/10.1145/3719027.3744858) | Android App Fuzzing |
| [Parcel Mismatch Demystified: Addressing a Decade-Old Security Challenge in Android](https://dl.acm.org/doi/10.1145/3719027.3765034) | Android IPC Security |
| [Augmenting Search-based Program Synthesis with Local Inference Rules to Improve Black-box Deobfuscation](https://dl.acm.org/doi/10.1145/3719027.3765134) | Binary Deobfuscation |
| [RVISmith: Fuzzing Compilers for RVV Intrinsics](https://dl.acm.org/doi/10.1145/3719027.3744790) | Compiler Fuzzing |
| [IOValve: Leakage-Free I/O Sandbox for Large-Scale Untrusted Data Processing](https://dl.acm.org/doi/10.1145/3719027.3765121) | Confidential Computing I/O |
| [GPU Travelling: Efficient Confidential Collaborative Training with TEE-Enabled GPUs](https://dl.acm.org/doi/10.1145/3719027.3765029) | Confidential GPU Collaborative Training |
| [Hardening Deep Neural Network Binaries against Reverse Engineering Attacks](https://dl.acm.org/doi/10.1145/3719027.3765144) | DNN Binary Hardening |
| [Enabling Secure and Efficient Data Loss Prevention with a Retention-aware Versioning SSD](https://dl.acm.org/doi/10.1145/3719027.3765135) | Data Loss Prevention Storage |
| [BLACKOUT: Data-Oblivious Computation with Blinded Capabilities](https://dl.acm.org/doi/10.1145/3719027.3765169) | Data-Oblivious Computation |
| [Error Messages to Fuzzing: Detecting XPS Parsing Vulnerabilities in Windows Printing Components](https://dl.acm.org/doi/10.1145/3719027.3744807) | Document Parsing Fuzzing |
| [Dynamic Vulnerability Patching for Heterogeneous Embedded Systems Using Stack Frame Reconstruction](https://dl.acm.org/doi/10.1145/3719027.3765200) | Dynamic Embedded Patching |
| [Protocol-Aware Firmware Rehosting for Effective Fuzzing of Embedded Network Stacks](https://dl.acm.org/doi/10.1145/3719027.3765125) | Embedded Network Stack Fuzzing |
| [Recover Function Signature from Combined Constraints](https://dl.acm.org/doi/10.1145/3719027.3765089) | Function Signature Recovery |
| [Deprivileging Low-Level GPU Drivers Efficiently with User-Space Processes and CHERI Compartments](https://dl.acm.org/doi/10.1145/3719027.3765036) | GPU Driver Deprivileging |
| [A System Framework to Symbolically Explore Intel TDX Module Execution](https://dl.acm.org/doi/10.1145/3719027.3765212) | Intel TDX Symbolic Analysis |
| [Sleeping Giants - Activating Dormant Java Deserialization Gadget Chains through Stealthy Code Changes](https://dl.acm.org/doi/10.1145/3719027.3765031) | Java Deserialization Vulnerabilities |
| [SyzParam: Incorporating Runtime Parameters into Kernel Driver Fuzzing](https://dl.acm.org/doi/10.1145/3719027.3744838) | Kernel Driver Fuzzing |
| [CROSS-X: Generalized and Stable Cross-Cache Attack on the Linux Kernel](https://dl.acm.org/doi/10.1145/3719027.3765152) | Kernel Exploitation Techniques |
| [SyzSpec: Specification Generation for Linux Kernel Fuzzing via Under-Constrained Symbolic Execution](https://dl.acm.org/doi/10.1145/3719027.3744811) | Kernel Fuzzing |
| [Tide: An Efficient Kernel-level Isolation Execution Environment on AArch64 via Dynamically Adjusting Output Address Size](https://dl.acm.org/doi/10.1145/3719027.3765111) | Kernel-level Isolation |
| [Dangers Behind Access Control: Understanding and Exploiting Implicit Permissions in Kubernetes](https://dl.acm.org/doi/10.1145/3719027.3765106) | Kubernetes Access Control |
| [Give LLMs a Security Course: Securing Retrieval-Augmented Code Generation via Knowledge Injection](https://dl.acm.org/doi/10.1145/3719027.3765049) | LLM Code Generation Security |
| [PromeFuzz: A Knowledge-Driven Approach to Fuzzing Harness Generation with Large Language Models](https://dl.acm.org/doi/10.1145/3719027.3765222) | LLM-driven Fuzzing Harness Generation |
| [Disa: Accurate Learning-based Static Disassembly with Attentions](https://dl.acm.org/doi/10.1145/3719027.3744828) | Learning-based Disassembly |
| [Reviving Discarded Vulnerabilities: Exploiting Previously Unexploitable Linux Kernel Bugs Through Control Metadata Fields](https://dl.acm.org/doi/10.1145/3719027.3744841) | Linux Kernel Exploitation |
| [BASTAG: Byte-level Access Control on Shared Memory using ARM Memory Tagging Extension](https://dl.acm.org/doi/10.1145/3719027.3744849) | Memory Tagging Extension Security |
| [Adversarially Robust Assembly Language Model for Packed Executables Detection](https://dl.acm.org/doi/10.1145/3719027.3765157) | Packer Detection using ML |
| [Dynamic Detection of Vulnerable DMA Race Conditions](https://dl.acm.org/doi/10.1145/3719027.3765126) | Race Condition Detection |
| [Validating Interior Gateway Routing Protocols via Equivalent Topology Synthesis](https://dl.acm.org/doi/10.1145/3719027.3744826) | Routing Protocol Validation |
| [Don't Panic! Finding Bugs Hidden Behind Rust Runtime Safety Checks](https://dl.acm.org/doi/10.1145/3719027.3765142) | Rust Fuzzing |
| [Securing Mixed Rust with Hardware Capabilities](https://dl.acm.org/doi/10.1145/3719027.3744861) | Rust Security Hardware Capabilities |
| [Styled to Steal: The Overlooked Attack Surface in Email Clients](https://dl.acm.org/doi/10.1145/3719027.3765189) | Scriptless Email Attacks |
| [PickleBall: Secure Deserialization of Pickle-based Machine Learning Models](https://dl.acm.org/doi/10.1145/3719027.3765037) | Secure Deserialization |
| [Empirical Security Analysis of Software-based Fault Isolation through Controlled Fault Injection](https://dl.acm.org/doi/10.1145/3719027.3765027) | Software Fault Isolation Analysis |
| [Beyond Tag Collision: Cluster-based Memory Management for Tag-based Sanitizers](https://dl.acm.org/doi/10.1145/3719027.3765059) | Tag-based Memory Sanitization |
| [Rethinking Tamper-Evident Logging: A High-Performance, Co-Designed Auditing System](https://dl.acm.org/doi/10.1145/3719027.3765024) | Tamper-Evident Audit Logging |
| [Attestable Builds: Compiling Verifiable Binaries on Untrusted Systems using Trusted Execution Environments](https://dl.acm.org/doi/10.1145/3719027.3765128) | Trusted Execution Environments |
| [Windows plays Jenga: Uncovering Design Weaknesses in Windows File System Security](https://dl.acm.org/doi/10.1145/3719027.3765217) | Windows File System Security |
| [Needle in a Haystack: Automated and Scalable Vulnerability Hunting in the Windows ALPC Sea](https://dl.acm.org/doi/10.1145/3719027.3765180) | Windows RPC/ALPC Fuzzing |
| [Fuzzing Processing Pipelines for Zero-Knowledge Circuits](https://dl.acm.org/doi/10.1145/3719027.3744791) | ZK Pipeline Fuzzing |
| [Chekhov's Gun: Uncovering Hidden Risks in macOS Application-Sandboxed PID-Domain Services](https://dl.acm.org/doi/10.1145/3719027.3765205) | macOS Sandbox Security |

---

## Security Usability and Measurement

*32 papers*

| Paper | Sub-area |
|-------|----------|
| [A Decade-long Landscape of Advanced Persistent Threats: Longitudinal Analysis and Global Trends](https://dl.acm.org/doi/10.1145/3719027.3765085) | APT Longitudinal Analysis |
| [Layered, Overlapping, and Inconsistent: A Large-Scale Analysis of the Multiple Privacy Policies and Controls of U.S. Banks](https://dl.acm.org/doi/10.1145/3719027.3765072) | Bank Privacy Policy Analysis |
| [Empowering Parents to Support Children's Online Security and Privacy: Findings from a Randomized Controlled Trial](https://dl.acm.org/doi/10.1145/3719027.3765214) | Children's Online Safety |
| [The Challenges and Opportunities with Cybersecurity Regulations: A Case Study of the US Electric Power Sector](https://dl.acm.org/doi/10.1145/3719027.3765184) | Cybersecurity Regulation Measurement |
| [Walking The Last Mile: Studying Decompiler Output Correction in Practice](https://dl.acm.org/doi/10.1145/3719027.3765040) | Decompilation Usability |
| [The Importance of Being Discrete: Measuring the Impact of Discretization in End-to-End Differentially Private Synthetic Data](https://dl.acm.org/doi/10.1145/3719027.3765091) | Differential Privacy for Synthetic Data |
| [Digital Safety for Children with Intellectual Disabilities When Using Mobile Devices from Parents' and Teachers' Perspectives](https://dl.acm.org/doi/10.1145/3719027.3765101) | Digital Safety for Children with ID |
| ['We just did not have that on the embedded system': Insights and Challenges for Securing Microcontroller Systems from the Embedded CTF Competitions](https://dl.acm.org/doi/10.1145/3719027.3765039) | Embedded System Security Challenges |
| [On Hyperparameters and Backdoor-Resistance in Horizontal Federated Learning](https://dl.acm.org/doi/10.1145/3719027.3765211) | Federated Learning Security |
| [A Qualitative Analysis of Fuzzer Usability and Challenges](https://dl.acm.org/doi/10.1145/3719027.3765055) | Fuzzing Tool Usability |
| [How to Design Secure Honey Vault Schemes](https://dl.acm.org/doi/10.1145/3719027.3765162) | Honey Vault Design |
| [UnsafeBench: Benchmarking Image Safety Classifiers on Real-World and AI-Generated Images](https://dl.acm.org/doi/10.1145/3719027.3765088) | Image Safety Classification Benchmark |
| [YouthSafe: A Youth-Centric Safety Benchmark and Safeguard Model for Large Language Models](https://dl.acm.org/doi/10.1145/3719027.3765168) | LLM Safety Benchmark |
| [Measuring and Augmenting Large Language Models for Solving Capture-the-Flag Challenges](https://dl.acm.org/doi/10.1145/3719027.3744855) | LLM for Capture-the-Flag |
| [Noise and Stress Don't Help With Learning: A Qualitative Study to Inform Design of Effective Cybersecurity Awareness in Manufacturing Environments](https://dl.acm.org/doi/10.1145/3719027.3744880) | Manufacturing Cybersecurity Awareness |
| [A Sea of Cyber Threats: Maritime Cybersecurity from the Perspective of Mariners](https://dl.acm.org/doi/10.1145/3719027.3744816) | Maritime Security Awareness |
| [Leaky Apps: Large-scale Analysis of Secrets Distributed in Android and iOS Apps](https://dl.acm.org/doi/10.1145/3719027.3765033) | Mobile App Secret Detection |
| [How Blind and Low-Vision Users Manage Their Passwords](https://dl.acm.org/doi/10.1145/3719027.3765081) | Password Management for BLV Users |
| [Exposing the Roots of DNS Abuse: A Data-Driven Analysis of Key Factors Behind Phishing Domain Registrations](https://dl.acm.org/doi/10.1145/3719027.3744869) | Phishing Domain Registration Analysis |
| [Phishing Susceptibility and the (In-)Effectiveness of Common Anti-Phishing Interventions in a Large University Hospital](https://dl.acm.org/doi/10.1145/3719027.3765164) | Phishing Susceptibility |
| [Security and Privacy Perceptions of Pakistani Facebook Matrimony Group Users](https://dl.acm.org/doi/10.1145/3719027.3765221) | Privacy Perceptions in Social Networks |
| ['Is this a scam?': The Nature and Quality of Reddit Discussion about Scams](https://dl.acm.org/doi/10.1145/3719027.3765030) | Scam Discussion Analysis |
| [It Should Be Easy but... New Users' Experiences and Challenges with Secret Management Tools](https://dl.acm.org/doi/10.1145/3719027.3765065) | Secret Management Tool Usability |
| [Ethics in Computer Security Research: A Data-Driven Assessment of the Past, the Present, and the Possible Future](https://dl.acm.org/doi/10.1145/3719027.3765071) | Security Research Ethics |
| [Quantifying Security Training in Organizations Through the Analysis of U.S. SEC 10-K Filings](https://dl.acm.org/doi/10.1145/3719027.3765179) | Security Training Measurement |
| [An Empirical Study Measuring In-The-Wild Cryptographic Microarchitectural Side-Channel Patches](https://dl.acm.org/doi/10.1145/3719027.3744881) | Side-Channel Patch Analysis |
| [Can IOCs Impose Cost? The Effects of Publishing Threat Intelligence on Adversary Behavior](https://dl.acm.org/doi/10.1145/3719027.3765026) | Threat Intelligence Impact Measurement |
| [Hidden in Plain Bytes: Investigating Interpersonal Account Compromise with Data Exports](https://dl.acm.org/doi/10.1145/3719027.3765147) | Usable Account Security |
| [Virtual Reality, Real Problems: A Longitudinal Security Analysis of VR Firmware](https://dl.acm.org/doi/10.1145/3719027.3765102) | VR Firmware Security |
| [Conflicting Scores, Confusing Signals: An Empirical Study of Vulnerability Scoring Systems](https://dl.acm.org/doi/10.1145/3719027.3765210) | Vulnerability Scoring Systems |
| [Automatically Detecting Online Deceptive Patterns](https://dl.acm.org/doi/10.1145/3719027.3765191) | Web Deception Detection |
| [WhisperTest: A Voice-Control-based Library for iOS UI Automation](https://dl.acm.org/doi/10.1145/3719027.3765183) | iOS Dynamic Analysis |

---

## Privacy and Anonymity

*28 papers*

| Paper | Sub-area |
|-------|----------|
| [Sabot: Efficient and Strongly Anonymous Bootstrapping of Communication Channels](https://dl.acm.org/doi/10.1145/3719027.3744803) | Anonymous Communication |
| [Posterior Security: Anonymity and Message Hiding of Standard Signatures](https://dl.acm.org/doi/10.1145/3719027.3744797) | Anonymous Signatures |
| [BFId: Identity Inference Attacks Utilizing Beamforming Feedback Information](https://dl.acm.org/doi/10.1145/3719027.3765062) | Beamforming Identity Inference |
| [Byte by Byte: Unmasking Browser Fingerprinting at the Function Level using V8 Bytecode Transformers](https://dl.acm.org/doi/10.1145/3719027.3765158) | Browser Fingerprinting Detection |
| [Accuracy for Differentially Private Quotients by Fractional Uncertainties](https://dl.acm.org/doi/10.1145/3719027.3744799) | DP Accuracy Metrics |
| [Peekaboo, I See Your Queries: Passive Attacks Against DSSE Via Intermittent Observations](https://dl.acm.org/doi/10.1145/3719027.3765075) | DSSE Passive Attacks |
| [Timing Attacks on Differential Privacy are Practical](https://dl.acm.org/doi/10.1145/3719027.3765146) | Differential Privacy Timing Attacks |
| [Harnessing Sparsification in Federated Learning: A Secure, Efficient, and Differentially Private Realization](https://dl.acm.org/doi/10.1145/3719027.3765044) | Differentially Private Federated Learning |
| [SlicedPIR: Offloading Heavyweight Work with NTT](https://dl.acm.org/doi/10.1145/3719027.3765154) | Distributed Private Information Retrieval |
| [Managing Correlations in Data and Privacy Demand](https://dl.acm.org/doi/10.1145/3719027.3765048) | Heterogeneous Differential Privacy |
| [Poisoning Attacks to Local Differential Privacy for Ranking Estimation](https://dl.acm.org/doi/10.1145/3719027.3744821) | LDP Poisoning Attacks |
| [Mitigating Data Poisoning Attacks to Local Differential Privacy](https://dl.acm.org/doi/10.1145/3719027.3744839) | LDP Poisoning Defenses |
| [Riddle Me This! Stealthy Membership Inference for Retrieval-Augmented Generation](https://dl.acm.org/doi/10.1145/3719027.3744840) | LLM Membership Inference |
| [Nebula: Efficient, Private and Accurate Histogram Estimation](https://dl.acm.org/doi/10.1145/3719027.3744789) | Local Differential Privacy |
| [Can Personal Health Information Be Secured in LLM? Privacy Attack and Defense in the Medical Domain](https://dl.acm.org/doi/10.1145/3719027.3765105) | Medical LLM Privacy |
| [Anonymity Unveiled: A Practical Framework for Auditing Data Use in Deep Learning Models](https://dl.acm.org/doi/10.1145/3719027.3744794) | Membership Inference |
| [DCMI: A Differential Calibration Membership Inference Attack Against Retrieval-Augmented Generation](https://dl.acm.org/doi/10.1145/3719027.3765103) | Membership Inference on RAG |
| [PIIxel Leaks: Passive Identification of Personally Identifiable Information Leakage through Meta Pixel](https://dl.acm.org/doi/10.1145/3719027.3765113) | Meta Pixel PII Leakage |
| [PAnDA: Rethinking Metric Differential Privacy Optimization at Scale with Anchor-Based Approximation](https://dl.acm.org/doi/10.1145/3719027.3765042) | Metric Differential Privacy |
| [Fingerprinting SDKs for Mobile Apps and Where to Find Them: Understanding the Market for Device Fingerprinting](https://dl.acm.org/doi/10.1145/3719027.3744877) | Mobile Device Fingerprinting |
| [One-Sided Bounded Noise: Theory, Optimization Algorithms and Applications](https://dl.acm.org/doi/10.1145/3719027.3765110) | One-Sided Bounded Noise |
| [Optimal Mechanisms for Quantum Local Differential Privacy](https://dl.acm.org/doi/10.1145/3719027.3765178) | Quantum Local Differential Privacy |
| [Amigo: Secure Group Mesh Messaging in Realistic Protest Settings](https://dl.acm.org/doi/10.1145/3719027.3765133) | Secure Mesh Messaging |
| [Counting Subgraphs under Shuffle Differential Privacy](https://dl.acm.org/doi/10.1145/3719027.3765047) | Shuffle DP Subgraph Counting |
| [Systematic Assessment of Tabular Data Synthesis](https://dl.acm.org/doi/10.1145/3719027.3765067) | Tabular Data Synthesis Evaluation |
| [Exploiting the Shared Storage API](https://dl.acm.org/doi/10.1145/3719027.3744848) | Web Tracking Privacy |
| [LZKSA: Lattice-Based Special Zero-Knowledge Proofs for Secure Aggregation's Input Verification](https://dl.acm.org/doi/10.1145/3719027.3744812) | Zero-Knowledge Proofs for Secure Aggregation |
| [Exposing Privacy Risks in Anonymizing Clinical Data: Combinatorial Refinement Attacks on k-Anonymity Without Auxiliary Information](https://dl.acm.org/doi/10.1145/3719027.3765139) | k-Anonymity Attacks |

---

## Hardware, Side Channels, and Cyber Physical Systems

*26 papers*

| Paper | Sub-area |
|-------|----------|
| [Threat from Windshield: Vehicle Windows as Involuntary Attack Sources on Automotive Voice Assistants](https://dl.acm.org/doi/10.1145/3719027.3765171) | Automotive Voice Assistant Attacks |
| [Asymmetry Vulnerability and Physical Attacks on Online Map Construction for Autonomous Driving](https://dl.acm.org/doi/10.1145/3719027.3765092) | Autonomous Driving Physical Attacks |
| [ConTest: Taming the Cyber-physical Input Space in Fuzz Testing with Control Theory](https://dl.acm.org/doi/10.1145/3719027.3765129) | CPS Fuzz Testing |
| [DiveFuzz: Enhancing CPU Fuzzing via Diverse Instruction Construction](https://dl.acm.org/doi/10.1145/3719027.3765167) | CPU Fuzzing |
| [GhostCache: Timer- and Counter-Free Cache Attacks Exploiting Weak Coherence on RISC-V and ARM Chips](https://dl.acm.org/doi/10.1145/3719027.3744833) | Cache Side-Channel Attacks |
| [ExfilState: Automated Discovery of Timer-Free Cache Side Channels on ARM CPUs](https://dl.acm.org/doi/10.1145/3719027.3765061) | Cache Side-Channel Discovery |
| [Heracles: Chosen Plaintext Attack on AMD SEV-SNP](https://dl.acm.org/doi/10.1145/3719027.3765209) | Chosen Plaintext Attack on SEV |
| [TEMPEST-LoRa: Cross-Technology Covert Communication](https://dl.acm.org/doi/10.1145/3719027.3744817) | EM Covert Channels |
| [MOLE: Breaking GPU TEE with GPU-Embedded MCU](https://dl.acm.org/doi/10.1145/3719027.3744823) | GPU TEE Attacks |
| [HW-Spy: Handwriting Inference by Tracing Pen-Tail Movements](https://dl.acm.org/doi/10.1145/3719027.3765109) | Handwriting Inference Attack |
| [Towards Real-Time Defense against Object-Based LiDAR Attacks in Autonomous Driving](https://dl.acm.org/doi/10.1145/3719027.3765227) | LiDAR Adversarial Defense |
| [Combating Falsification of Speech Videos with Live Optical Signatures](https://dl.acm.org/doi/10.1145/3719027.3765112) | Live Optical Signature Defense |
| [FlexEmu: Towards Flexible MCU Peripheral Emulation](https://dl.acm.org/doi/10.1145/3719027.3765086) | MCU Firmware Emulation |
| [mUOV: Masking the Unbalanced Oil and Vinegar Digital Signature Scheme at First- and Higher-Order](https://dl.acm.org/doi/10.1145/3719027.3765188) | Masked Post-Quantum Signatures |
| [MileSan: Detecting Exploitable Microarchitectural Leakage via Differential Hardware-Software Taint Tracking](https://dl.acm.org/doi/10.1145/3719027.3765066) | Microarchitectural Leakage Detection |
| [Security-Aware Sensor Fusion with MATE: the Multi-Agent Trust Estimator](https://dl.acm.org/doi/10.1145/3719027.3765193) | Multi-Agent Sensor Fusion Security |
| [BOLT: Bandwidth-Optimized Lightning-Fast Oblivious Map powered by Secure HBM Accelerators](https://dl.acm.org/doi/10.1145/3719027.3765069) | Oblivious Map with HBM |
| [One Video to Steal Them All: 3D-Printing IP Theft through Optical Side-Channels](https://dl.acm.org/doi/10.1145/3719027.3744837) | Optical Side-Channel Attacks |
| [ControlLoc: Physical-World Hijacking Attack on Camera-based Perception in Autonomous Driving](https://dl.acm.org/doi/10.1145/3719027.3744842) | Physical Adversarial Attacks |
| [WireTap: Breaking Server SGX via DRAM Bus Interposition](https://dl.acm.org/doi/10.1145/3719027.3765204) | Physical Attacks on TEE |
| [Pixnapping: Bringing Pixel Stealing out of the Stone Age](https://dl.acm.org/doi/10.1145/3719027.3765093) | Pixel Stealing Side-Channel |
| [RISCover: Automatic Discovery of User-exploitable Architectural Security Vulnerabilities in Closed-Source RISC-V CPUs](https://dl.acm.org/doi/10.1145/3719027.3765141) | RISC-V Architectural Vulnerability Detection |
| [CHaRM: Checkpointed and Hashed Counters for Flexible and Efficient Rowhammer Mitigation](https://dl.acm.org/doi/10.1145/3719027.3765021) | Rowhammer Mitigation |
| [RMPocalypse: How a Catch-22 Breaks AMD SEV-SNP](https://dl.acm.org/doi/10.1145/3719027.3765233) | SEV-SNP Vulnerability Attack |
| [PipID: Light-Pupillary Response Based User Authentication for Virtual Reality](https://dl.acm.org/doi/10.1145/3719027.3744850) | VR Authentication |
| [ZVDetector: State-Guided Vulnerability Detection System for Zigbee Devices](https://dl.acm.org/doi/10.1145/3719027.3765035) | Zigbee Device Fuzzing |

---

## Network Security

*20 papers*

| Paper | Sub-area |
|-------|----------|
| [5G-RNAKA : A Random Number-based Authentication and Key Agreement Protocol for 5G Systems](https://dl.acm.org/doi/10.1145/3719027.3744844) | 5G Authentication Protocol |
| [Uncovering Hidden Paths in 5G: Exploiting Protocol Tunneling and Network Boundary Bridging](https://dl.acm.org/doi/10.1145/3719027.3765206) | 5G Network Security |
| [OCR-APT: Reconstructing APT Stories from Audit Logs using Subgraph Anomaly Detection and LLMs](https://dl.acm.org/doi/10.1145/3719027.3765219) | APT Detection and Analysis |
| [Exploring and Analyzing Cross Layer DoS Attack Against UDP-based Services on Linux](https://dl.acm.org/doi/10.1145/3719027.3744878) | Cross-Layer DoS Vulnerability |
| [FlowSentry: Accelerating NetFlow-based DDoS Detection](https://dl.acm.org/doi/10.1145/3719027.3744800) | DDoS Detection |
| [RebirthDay Attack: Reviving DNS Cache Poisoning with the Birthday Paradox](https://dl.acm.org/doi/10.1145/3719027.3744832) | DNS Cache Poisoning |
| [Forward to Hell? On the Potentials of Misusing Transparent DNS Forwarders in Reflective Amplification Attacks](https://dl.acm.org/doi/10.1145/3719027.3765096) | DNS Reflective Amplification |
| [Fingerprinting Deep Packet Inspection Devices by their Ambiguities](https://dl.acm.org/doi/10.1145/3719027.3765145) | Deep Packet Inspection Fingerprinting |
| [Don't Look Up: There Are Sensitive Internal Links in the Clear on GEO Satellites](https://dl.acm.org/doi/10.1145/3719027.3765198) | GEO Satellite Traffic Analysis |
| [CITesting: Systematic Testing of Context Integrity Violations in LTE Core Networks](https://dl.acm.org/doi/10.1145/3719027.3765230) | LTE Network Security |
| [Training with Only 1.0 ‰ Samples: Malicious Traffic Detection via Cross-Modality Feature Fusion](https://dl.acm.org/doi/10.1145/3719027.3765143) | ML-based Traffic Detection |
| [Off-Path TCP Exploits: PMTUD Breaks TCP Connection Isolation in IP Address Sharing Scenarios](https://dl.acm.org/doi/10.1145/3719027.3744888) | PMTUD TCP Hijacking Attacks |
| [1BIT: Persistent Path Validation with Customized Noise Signal Characteristics](https://dl.acm.org/doi/10.1145/3719027.3744819) | Path Validation |
| [SISTAR: An Efficient DDoS Detection and Mitigation Framework Utilizing Programmable Data Planes](https://dl.acm.org/doi/10.1145/3719027.3765046) | Programmable DDoS Defense |
| [Right the Ship: Assessing the Legitimacy of Invalid Routes in RPKI](https://dl.acm.org/doi/10.1145/3719027.3744853) | RPKI Route Legitimacy Assessment |
| [On the Security of SSH Client Signatures](https://dl.acm.org/doi/10.1145/3719027.3765079) | SSH Client Key Security |
| [Finding SSH Strict Key Exchange Violations by State Learning](https://dl.acm.org/doi/10.1145/3719027.3765208) | SSH Protocol Security |
| [ScannerGrouper: A Generalizable and Effective Scanning Organization Identification System Toward the Open World](https://dl.acm.org/doi/10.1145/3719027.3765053) | Scanner Organization Attribution |
| [Discovering and Exploiting IoT Device Hidden Attributes: A New Vulnerability in Smart Homes](https://dl.acm.org/doi/10.1145/3719027.3744847) | Smart Home Vulnerability Discovery |
| [Swallow: A Transfer-Robust Website Fingerprinting Attack via Consistent Feature Learning](https://dl.acm.org/doi/10.1145/3719027.3744795) | Website Fingerprinting Attack |

---

## Blockchain and Distributed Systems

*16 papers*

| Paper | Sub-area |
|-------|----------|
| [Bitcoin Under Volatile Block Rewards: How Mempool Statistics Can Influence Bitcoin Mining](https://dl.acm.org/doi/10.1145/3719027.3744875) | Bitcoin Mining Strategy Analysis |
| [Time Tells All: Deanonymization of Blockchain RPC Users with Zero Transaction Fee](https://dl.acm.org/doi/10.1145/3719027.3765082) | Blockchain Privacy Deanonymization |
| [Realizing Corrupted-Shard Tolerance: A Sharding Blockchain with Preserving Global Resilience](https://dl.acm.org/doi/10.1145/3719027.3765132) | Blockchain Sharding Security |
| [Accountable Liveness](https://dl.acm.org/doi/10.1145/3719027.3765032) | Consensus Protocol Accountability |
| [Efficient Constant-Size Linkable Ring Signatures for Ad-Hoc Rings via Pairing-Based Set Membership Arguments](https://dl.acm.org/doi/10.1145/3719027.3744830) | Constant-Size Ring Signatures |
| [Aegis: Tethering a Blockchain with Primary-Chain Stake](https://dl.acm.org/doi/10.1145/3719027.3744885) | Cross-Chain Security |
| [Denial of Sequencing Attacks in Ethereum Layer 2 Rollups](https://dl.acm.org/doi/10.1145/3719027.3765100) | Layer 2 Rollup Security |
| [On Frontrunning Risks in Batch-Order Fair Systems for Blockchains](https://dl.acm.org/doi/10.1145/3719027.3744879) | MEV and Frontrunning |
| [How to Beat Nakamoto in the Race](https://dl.acm.org/doi/10.1145/3719027.3765058) | Nakamoto Consensus Security |
| [Mining in Logarithmic Space with Variable Difficulty](https://dl.acm.org/doi/10.1145/3719027.3744874) | Non-Interactive PoW Proofs |
| [Committee Selection with Non-Proportional Weights](https://dl.acm.org/doi/10.1145/3719027.3765074) | Proof-of-Stake Committee Selection |
| [Forking the RANDAO: Manipulating Ethereum's Distributed Randomness Beacon](https://dl.acm.org/doi/10.1145/3719027.3744852) | RANDAO Manipulation Attack |
| [Elastic Restaking Networks: United we fall, (partially) divided we stand](https://dl.acm.org/doi/10.1145/3719027.3765077) | Restaking Network Security |
| [A Secure Sequencer and Data Availability Committee for Rollups](https://dl.acm.org/doi/10.1145/3719027.3765187) | Rollup Data Availability |
| [Breaking Omertà: On Threshold Cryptography, Smart Collusion, and Whistleblowing](https://dl.acm.org/doi/10.1145/3719027.3765087) | Threshold Cryptography |
| [Lite-PoT: Practical Powers-of-Tau Setup Ceremony](https://dl.acm.org/doi/10.1145/3719027.3765182) | zk-SNARK Trusted Setup |

---

## Formal Methods and Programming Languages

*16 papers*

| Paper | Sub-area |
|-------|----------|
| [Logical Relations for Formally Verified Authenticated Data Structures](https://dl.acm.org/doi/10.1145/3719027.3744801) | Authenticated Data Structures |
| [Generalized Security-Preserving Refinement for Concurrent Systems](https://dl.acm.org/doi/10.1145/3719027.3765138) | Concurrent Information Flow Security |
| [Securing Cryptographic Software via Typed Assembly Language](https://dl.acm.org/doi/10.1145/3719027.3765116) | Constant-Time Implementation |
| [Jazzline: Composable CryptoLine Functional Correctness Proofs for Jasmin Programs](https://dl.acm.org/doi/10.1145/3719027.3744814) | Cryptographic Proof Integration |
| [Formal Security and Functional Verification of Cryptographic Protocol Implementations in Rust](https://dl.acm.org/doi/10.1145/3719027.3765213) | Cryptographic Protocol Verification |
| [Approximate Algorithms for Verifying Differential Privacy with Gaussian Distributions](https://dl.acm.org/doi/10.1145/3719027.3765043) | Differential Privacy Verification |
| [ILA: Correctness via Type Checking for Fully Homomorphic Encryption](https://dl.acm.org/doi/10.1145/3719027.3765068) | FHE Correctness Verification |
| [Synthesis of Sound and Precise Leakage Contracts for Open-Source RISC-V Processors](https://dl.acm.org/doi/10.1145/3719027.3765148) | Hardware Side-Channel Analysis |
| [Formally Verified Correctness Bounds for Lattice-Based Cryptography](https://dl.acm.org/doi/10.1145/3719027.3765218) | Post-Quantum Cryptography Verification |
| [Privacy-Preserving Runtime Verification](https://dl.acm.org/doi/10.1145/3719027.3765137) | Privacy-Preserving Runtime Verification |
| [Breaking and Provably Restoring Authentication: A Formal Analysis of SPDM 1.2 including Cross-Protocol Attacks](https://dl.acm.org/doi/10.1145/3719027.3744865) | Protocol Security Analysis |
| [Protocols to Code: Formal Verification of a Secure Next-Generation Internet Router](https://dl.acm.org/doi/10.1145/3719027.3765104) | Router Protocol Verification |
| [Looping for Good: Cyclic Proofs for Security Protocols](https://dl.acm.org/doi/10.1145/3719027.3765131) | Security Protocol Verification |
| [Secure Parsing and Serializing with Separation Logic Applied to CBOR, CDDL, and COSE](https://dl.acm.org/doi/10.1145/3719027.3765120) | Verified Binary Parsing |
| [Wanilla: Sound Noninterference Analysis for WebAssembly](https://dl.acm.org/doi/10.1145/3719027.3765156) | WebAssembly Information Flow |
| [Towards a Formal Foundation for Blockchain ZK Rollups](https://dl.acm.org/doi/10.1145/3719027.3765115) | ZK Rollup Formal Verification |

---

## Web Security

*16 papers*

| Paper | Sub-area |
|-------|----------|
| [ForeDroid: Scenario-Aware Analysis for Android Malware Detection and Explanation](https://dl.acm.org/doi/10.1145/3719027.3765207) | Android Malware Detection |
| [Be Aware of What You Let Pass: Demystifying URL-based Authentication Bypass Vulnerability in Java Web Applications](https://dl.acm.org/doi/10.1145/3719027.3765199) | Authentication Bypass Vulnerability |
| [In the DOM We Trust: Exploring the Hidden Dangers of Reading from the DOM on the Web](https://dl.acm.org/doi/10.1145/3719027.3765117) | DOM-Based Attacks |
| [Deep Dive into In-app Browsers: Uncovering Hidden Pitfalls in Certificate Validation](https://dl.acm.org/doi/10.1145/3719027.3765215) | In-app Browser Certificate Security |
| [Same Script, Different Behavior: Characterizing Divergent JavaScript Execution Across Different Device Platforms](https://dl.acm.org/doi/10.1145/3719027.3765202) | JavaScript Execution Analysis |
| [Analyzing PDFs like Binaries: Adversarially Robust PDF Malware Analysis via Intermediate Representation and Language Model](https://dl.acm.org/doi/10.1145/3719027.3744829) | PDF Malware Detection |
| [Head(er)s Up! Detecting Security Header Inconsistencies in Browsers](https://dl.acm.org/doi/10.1145/3719027.3765119) | Security Header Analysis |
| [NodeShield: Runtime Enforcement of Security-Enhanced SBOMs for Node.js](https://dl.acm.org/doi/10.1145/3719027.3765136) | Software Supply Chain Security |
| [BACScan: Automatic Black-Box Detection of Broken-Access-Control Vulnerabilities in Web Applications](https://dl.acm.org/doi/10.1145/3719027.3744825) | Web Access Control Vulnerability Detection |
| [Lock the Door But Keep the Window Open: Extracting App-Protected Accessibility Information from Browser-Rendered Websites](https://dl.acm.org/doi/10.1145/3719027.3744822) | Web Accessibility Attacks |
| [The Power to Never Be Wrong: Evasions and Anachronistic Attacks Against Web Archives](https://dl.acm.org/doi/10.1145/3719027.3765051) | Web Archive Attacks |
| [Passwords and FIDO2 Are Meant To Be Secret: A Practical Secure Authentication Channel for Web Browsers](https://dl.acm.org/doi/10.1145/3719027.3765195) | Web Authentication Security |
| [Enhanced Web Application Security Through Proactive Dead Drop Resolver Remediation](https://dl.acm.org/doi/10.1145/3719027.3744860) | Web Malware Forensics |
| [What Gets Measured Gets Managed: Mitigating Supply Chain Attacks with a Link Integrity Management System](https://dl.acm.org/doi/10.1145/3719027.3765094) | Web Resource Integrity |
| [Local Frames: Exploiting Inherited Origins to Bypass Content Blockers](https://dl.acm.org/doi/10.1145/3719027.3744843) | Web Tracking Bypass |
| [GAPDiS: Gradient-Assisted Perturbation Design via Sequence Editing for Website Fingerprinting Defense](https://dl.acm.org/doi/10.1145/3719027.3765084) | Website Fingerprinting Defense |

---

## LLMs and Web Security

*3 papers*

| Paper | Sub-area |
|-------|----------|
| [The Odyssey of robots.txt Governance: Measuring Convention Implications of Web Bots in Large Language Model Services](https://dl.acm.org/doi/10.1145/3719027.3765063) | LLM Bot Compliance Measurement |
| [JsDeObsBench: Measuring and Benchmarking LLMs for JavaScript Deobfuscation](https://dl.acm.org/doi/10.1145/3719027.3744871) | LLM for JavaScript Deobfuscation |
| [Oedipus: LLM-enchanced Reasoning CAPTCHA Solver](https://dl.acm.org/doi/10.1145/3719027.3744872) | LLM-based CAPTCHA Solving |

---

## Usability, Blockchain and Machine Learning

*3 papers*

| Paper | Sub-area |
|-------|----------|
| [Optimistic, Signature-Free Reliable Broadcast and Its Applications](https://dl.acm.org/doi/10.1145/3719027.3765220) | Byzantine Reliable Broadcast |
| [Competing for Attention: An Interview Study with Participants of Cryptography Competitions](https://dl.acm.org/doi/10.1145/3719027.3765201) | Cryptography Competition Usability |
| [THOR: Secure Transformer Inference with Homomorphic Encryption](https://dl.acm.org/doi/10.1145/3719027.3765150) | Homomorphic Encryption for ML |

---

## Statistics

| Session / Track | Paper Count |
|-----------------|-------------|
| Applied Cryptography | 60 |
| Machine Learning and Security | 54 |
| Software Security | 42 |
| Security Usability and Measurement | 32 |
| Privacy and Anonymity | 28 |
| Hardware, Side Channels, and Cyber Physical Systems | 26 |
| Network Security | 20 |
| Blockchain and Distributed Systems | 16 |
| Formal Methods and Programming Languages | 16 |
| Web Security | 16 |
| LLMs and Web Security | 3 |
| Usability, Blockchain and Machine Learning | 3 |
| **Total** | **316** |

## Sub-Area Distribution

| Sub-area | Count |
|----------|-------|
| Homomorphic Encryption | 3 |
| Machine Unlearning | 2 |
| Anonymous Communication | 2 |
| Anonymous Signatures | 2 |
| Fully Homomorphic Encryption | 2 |
| Post-Quantum Cryptography | 2 |
| Threshold Cryptography | 2 |
| Secure Multi-Party Computation | 2 |
| LLM-based CAPTCHA Solving | 1 |
| LLM Bot Compliance Measurement | 1 |
| LLM for JavaScript Deobfuscation | 1 |
| Security Training Measurement | 1 |
| iOS Dynamic Analysis | 1 |
| Cybersecurity Regulation Measurement | 1 |
| Web Deception Detection | 1 |
| Maritime Security Awareness | 1 |
| LLM for Capture-the-Flag | 1 |
| Phishing Domain Registration Analysis | 1 |
| Manufacturing Cybersecurity Awareness | 1 |
| Side-Channel Patch Analysis | 1 |
| Threat Intelligence Impact Measurement | 1 |
| Vulnerability Scoring Systems | 1 |
| Federated Learning Security | 1 |
| Children's Online Safety | 1 |
| Privacy Perceptions in Social Networks | 1 |
| Scam Discussion Analysis | 1 |
| Mobile App Secret Detection | 1 |
| Embedded System Security Challenges | 1 |
| Decompilation Usability | 1 |
| Fuzzing Tool Usability | 1 |
| Secret Management Tool Usability | 1 |
| Security Research Ethics | 1 |
| Bank Privacy Policy Analysis | 1 |
| Password Management for BLV Users | 1 |
| APT Longitudinal Analysis | 1 |
| Image Safety Classification Benchmark | 1 |
| Differential Privacy for Synthetic Data | 1 |
| Digital Safety for Children with ID | 1 |
| VR Firmware Security | 1 |
| Usable Account Security | 1 |
| Honey Vault Design | 1 |
| Phishing Susceptibility | 1 |
| LLM Safety Benchmark | 1 |
| Hardware Side-Channel Analysis | 1 |
| WebAssembly Information Flow | 1 |
| Constant-Time Implementation | 1 |
| Post-Quantum Cryptography Verification | 1 |
| Authenticated Data Structures | 1 |
| Cryptographic Proof Integration | 1 |
| Protocol Security Analysis | 1 |
| Differential Privacy Verification | 1 |
| FHE Correctness Verification | 1 |
| Router Protocol Verification | 1 |
| ZK Rollup Formal Verification | 1 |
| Cryptographic Protocol Verification | 1 |
| Verified Binary Parsing | 1 |
| Security Protocol Verification | 1 |
| Privacy-Preserving Runtime Verification | 1 |
| Concurrent Information Flow Security | 1 |
| Data Loss Prevention Storage | 1 |
| Rust Fuzzing | 1 |
| DNN Binary Hardening | 1 |
| Kernel Exploitation Techniques | 1 |
| Compiler Fuzzing | 1 |
| ZK Pipeline Fuzzing | 1 |
| Document Parsing Fuzzing | 1 |
| Kernel Fuzzing | 1 |
| Routing Protocol Validation | 1 |
| Learning-based Disassembly | 1 |
| Kernel Driver Fuzzing | 1 |
| Linux Kernel Exploitation | 1 |
| Memory Tagging Extension Security | 1 |
| Android App Fuzzing | 1 |
| Rust Security Hardware Capabilities | 1 |
| LLM-driven Fuzzing Harness Generation | 1 |
| Packer Detection using ML | 1 |
| Data-Oblivious Computation | 1 |
| Windows RPC/ALPC Fuzzing | 1 |
| Scriptless Email Attacks | 1 |
| Tamper-Evident Audit Logging | 1 |
| Software Fault Isolation Analysis | 1 |
| Confidential GPU Collaborative Training | 1 |
| Java Deserialization Vulnerabilities | 1 |
| Android IPC Security | 1 |
| GPU Driver Deprivileging | 1 |
| Secure Deserialization | 1 |
| LLM Code Generation Security | 1 |
| Tag-based Memory Sanitization | 1 |
| Function Signature Recovery | 1 |
| Kubernetes Access Control | 1 |
| Kernel-level Isolation | 1 |
| Dynamic Embedded Patching | 1 |
| macOS Sandbox Security | 1 |
| Intel TDX Symbolic Analysis | 1 |
| Windows File System Security | 1 |
| Confidential Computing I/O | 1 |
| ACPI Firmware Attacks | 1 |
| Embedded Network Stack Fuzzing | 1 |
| Race Condition Detection | 1 |
| Trusted Execution Environments | 1 |
| Binary Deobfuscation | 1 |
| 5G Network Security | 1 |
| SSH Protocol Security | 1 |
| APT Detection and Analysis | 1 |
| LTE Network Security | 1 |
| Website Fingerprinting Attack | 1 |
| DDoS Detection | 1 |
| Path Validation | 1 |
| DNS Cache Poisoning | 1 |
| 5G Authentication Protocol | 1 |
| Smart Home Vulnerability Discovery | 1 |
| DNS Reflective Amplification | 1 |
| ML-based Traffic Detection | 1 |
| Deep Packet Inspection Fingerprinting | 1 |
| GEO Satellite Traffic Analysis | 1 |
| RPKI Route Legitimacy Assessment | 1 |
| Cross-Layer DoS Vulnerability | 1 |
| PMTUD TCP Hijacking Attacks | 1 |
| Programmable DDoS Defense | 1 |
| Scanner Organization Attribution | 1 |
| SSH Client Key Security | 1 |
| Secure Graph Neural Network Inference | 1 |
| Differentially Private Deep Learning | 1 |
| Zero-Knowledge Split Learning | 1 |
| RAG Code Generation Attacks | 1 |
| Split Learning Unlearning | 1 |
| Provenance Graph APT Detection | 1 |
| Android Malware Drift Adaptation | 1 |
| TEE for Model Protection | 1 |
| Backdoor Detection | 1 |
| Network Traffic Analysis | 1 |
| Federated Adversarial Training | 1 |
| Document Tampering Localization | 1 |
| LLM Watermarking | 1 |
| Membership Inference Attacks | 1 |
| LLM Privacy Attack | 1 |
| GNN Privacy | 1 |
| Side-Channel Attacks on LLMs | 1 |
| AIGC Watermarking | 1 |
| Poisoning Attacks on SuperNets | 1 |
| LLM Safety for Text-to-Image | 1 |
| LLM Prompt Injection Defense | 1 |
| Poisoning Attacks on Text-to-Image | 1 |
| Backdoor Stealthiness | 1 |
| Byzantine Robust Aggregation | 1 |
| LLM Data Extraction | 1 |
| Transferable Adversarial Attacks | 1 |
| Anti-Facial Recognition | 1 |
| Integrity Threat Detection | 1 |
| Adversarial Attacks on Voting | 1 |
| Federated Learning Backdoor Defense | 1 |
| XR User Authentication | 1 |
| LLM Agent Security | 1 |
| ML Artifact Authentication | 1 |
| Encrypted Traffic Classification | 1 |
| Adversarial Attacks on Weather Models | 1 |
| Secure Multi-Party Computation for ML | 1 |
| LLM Security: Prompt Injection | 1 |
| AI for Security: Malware Detection | 1 |
| LLM Security: Dataset Copyright Protection | 1 |
| Privacy-Preserving ML: Secure Inference | 1 |
| Privacy-Preserving ML: Homomorphic Encryption | 1 |
| LLM Security: Adversarial Attacks | 1 |
| Privacy-Preserving ML: Secure MPC | 1 |
| Differential Privacy: Image Synthesis | 1 |
| AI for Security: Model Auditing | 1 |
| AI for Security: Neural Network Repair | 1 |
| LLM Security: Retrieval-Augmented Generation | 1 |
| Privacy-Preserving ML: Configuration Attacks | 1 |
| Adversarial Machine Learning: Evasion Attacks | 1 |
| LLM Security: Data Poisoning | 1 |
| LLM Prompt Leakage | 1 |
| Model Robustness Certification | 1 |
| Private Approximate Nearest Neighbor Search | 1 |
| Threshold ECDSA | 1 |
| Secure Matrix Computation | 1 |
| Accountable Voting | 1 |
| Quadratic Voting | 1 |
| Encrypted Git Services | 1 |
| Secure Graph Processing | 1 |
| Oblivious Pseudorandom Function | 1 |
| Zero-Knowledge AI Inference | 1 |
| Homomorphic Permutation | 1 |
| Verifiable Computation | 1 |
| Data Structure Security | 1 |
| Private Information Retrieval | 1 |
| Password-Authenticated Key Exchange | 1 |
| Zero-Knowledge Proofs | 1 |
| Anonymous Credentials | 1 |
| Searchable Encryption | 1 |
| Private Set Union | 1 |
| Secret Sharing | 1 |
| Private Set Intersection | 1 |
| Secure Aggregation for Federated Learning | 1 |
| Authenticated Encryption | 1 |
| Oblivious Transfer Extension | 1 |
| Secure Messaging | 1 |
| Secure MPC for ML Training | 1 |
| Cryptanalysis of Deduplication | 1 |
| Threshold Encryption | 1 |
| Threshold FHE | 1 |
| Homomorphic Encryption Security | 1 |
| Anonymous Authentication | 1 |
| Threshold Signatures | 1 |
| Homomorphic Encryption Bootstrapping | 1 |
| Biometric Key Derivation | 1 |
| Biometric Authentication | 1 |
| Vector Oblivious Linear Evaluation | 1 |
| FHE Sparse Matrix Computation | 1 |
| Secure Multiparty Computation with Identifiable Abort | 1 |
| Secure Two-Party Graph Analysis | 1 |
| Verifiable Computation on Encrypted Data | 1 |
| Zero-Knowledge Proofs for Multiparty Homomorphic Encryption | 1 |
| Ciphertext Sanitization for Oblivious Computation | 1 |
| Multi-Party Private Set Operations | 1 |
| Garbled Private Information Retrieval | 1 |
| Secure Multi-Party Computation for Differential Privacy | 1 |
| Post-Quantum Threshold Ring Signatures | 1 |
| Fuzzy Private Set Intersection | 1 |
| Oblivious RAM | 1 |
| Hybrid Key Encapsulation | 1 |
| Local Differential Privacy | 1 |
| Membership Inference | 1 |
| DP Accuracy Metrics | 1 |
| Zero-Knowledge Proofs for Secure Aggregation | 1 |
| LDP Poisoning Attacks | 1 |
| LDP Poisoning Defenses | 1 |
| LLM Membership Inference | 1 |
| Web Tracking Privacy | 1 |
| Mobile Device Fingerprinting | 1 |
| Metric Differential Privacy | 1 |
| Differentially Private Federated Learning | 1 |
| Shuffle DP Subgraph Counting | 1 |
| Heterogeneous Differential Privacy | 1 |
| Beamforming Identity Inference | 1 |
| Tabular Data Synthesis Evaluation | 1 |
| DSSE Passive Attacks | 1 |
| Differential Privacy Timing Attacks | 1 |
| Distributed Private Information Retrieval | 1 |
| Browser Fingerprinting Detection | 1 |
| Quantum Local Differential Privacy | 1 |
| Membership Inference on RAG | 1 |
| Medical LLM Privacy | 1 |
| One-Sided Bounded Noise | 1 |
| Meta Pixel PII Leakage | 1 |
| Secure Mesh Messaging | 1 |
| k-Anonymity Attacks | 1 |
| EM Covert Channels | 1 |
| GPU TEE Attacks | 1 |
| Physical Attacks on TEE | 1 |
| Optical Side-Channel Attacks | 1 |
| Physical Adversarial Attacks | 1 |
| VR Authentication | 1 |
| CPU Fuzzing | 1 |
| Automotive Voice Assistant Attacks | 1 |
| Masked Post-Quantum Signatures | 1 |
| Multi-Agent Sensor Fusion Security | 1 |
| Rowhammer Mitigation | 1 |
| Zigbee Device Fuzzing | 1 |
| Cache Side-Channel Discovery | 1 |
| Microarchitectural Leakage Detection | 1 |
| Oblivious Map with HBM | 1 |
| MCU Firmware Emulation | 1 |
| Autonomous Driving Physical Attacks | 1 |
| Pixel Stealing Side-Channel | 1 |
| Handwriting Inference Attack | 1 |
| Live Optical Signature Defense | 1 |
| CPS Fuzz Testing | 1 |
| RISC-V Architectural Vulnerability Detection | 1 |
| Cache Side-Channel Attacks | 1 |
| Chosen Plaintext Attack on SEV | 1 |
| LiDAR Adversarial Defense | 1 |
| SEV-SNP Vulnerability Attack | 1 |
| Constant-Size Ring Signatures | 1 |
| RANDAO Manipulation Attack | 1 |
| Non-Interactive PoW Proofs | 1 |
| Bitcoin Mining Strategy Analysis | 1 |
| MEV and Frontrunning | 1 |
| Cross-Chain Security | 1 |
| Layer 2 Rollup Security | 1 |
| Blockchain Sharding Security | 1 |
| zk-SNARK Trusted Setup | 1 |
| Rollup Data Availability | 1 |
| Consensus Protocol Accountability | 1 |
| Nakamoto Consensus Security | 1 |
| Proof-of-Stake Committee Selection | 1 |
| Restaking Network Security | 1 |
| Blockchain Privacy Deanonymization | 1 |
| Web Accessibility Attacks | 1 |
| Web Access Control Vulnerability Detection | 1 |
| PDF Malware Detection | 1 |
| Web Tracking Bypass | 1 |
| Web Malware Forensics | 1 |
| Android Malware Detection | 1 |
| Software Supply Chain Security | 1 |
| Web Authentication Security | 1 |
| Authentication Bypass Vulnerability | 1 |
| JavaScript Execution Analysis | 1 |
| Web Archive Attacks | 1 |
| In-app Browser Certificate Security | 1 |
| Website Fingerprinting Defense | 1 |
| Web Resource Integrity | 1 |
| DOM-Based Attacks | 1 |
| Security Header Analysis | 1 |
| Cryptography Competition Usability | 1 |
| Homomorphic Encryption for ML | 1 |
| Byzantine Reliable Broadcast | 1 |
