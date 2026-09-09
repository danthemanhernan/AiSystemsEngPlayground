# Module 6: GPU architecture and distributed serving

## Learning goals

Understand HBM, tensor cores, NCCL, tensor parallelism, pipeline parallelism, data parallelism, and where vLLM/TensorRT-LLM/SGLang fit.

## Core vocabulary

- **HBM bandwidth:** rate at which accelerator memory can feed computation.
- **Tensor core:** specialized hardware for matrix operations.
- **Tensor parallelism:** split individual layer tensors across devices.
- **Pipeline parallelism:** place different model stages on different devices.
- **NCCL collective:** high-speed multi-GPU communication primitive.

## Distributed-systems analogy: a production line across buildings

Tensor parallelism divides one large machine across several buildings; every workpiece may require synchronized handoffs. Pipeline parallelism assigns consecutive stations to different buildings; bubbles appear while the line fills and drains. Data parallelism duplicates the full machine and sends different jobs to each copy. The fastest design is the one whose communication and memory costs fit the workload.

## Required lab: local inference server and token benchmark

1. Choose a small model/runtime that fits your hardware; record model size, quantization, and context length.
2. Start the server with an OpenAI-compatible endpoint.
3. Send one short prompt and confirm the response format.
4. Send a prompt with a known output length; measure TTFT and total time.
5. Repeat at concurrency `1`, `2`, `4`, and `8`; calculate output tokens/sec.
6. Record GPU memory usage and note when throughput stops scaling.
7. Write whether the bottleneck appears compute, memory, host transfer, or queueing.

## Checkpoint questions

1. When does HBM bandwidth matter more than arithmetic throughput?
2. Which parallelism strategy increases communication on every layer?
3. What does a pipeline bubble represent?
4. Which serving metric would you optimize first for an interactive assistant?

## Stretch project

Run the same benchmark with two batch sizes or quantization settings and produce a small throughput/latency/memory tradeoff table.
