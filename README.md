Real-Time Voice Translation Engine
A high-performance, asynchronous speech-to-text and translation pipeline built with Python, Faster-Whisper, and Multi-threading. This engine captures live audio stream, processes it using optimized Transformer models, and provides near-instant translation into a target language.

🚀 Key Features
Optimized Inference: Powered by faster-whisper, a reimplementation of OpenAI’s Whisper model using CTranslate2, achieving up to 4x faster speeds with reduced memory footprint.

Asynchronous Audio Pipeline: Uses a producer-consumer pattern with threading and queue to ensure zero-drop audio capture while the model is processing.

Intelligent Chunking: Implements a 5-second sliding window for audio processing to maintain context while ensuring low latency.

Dynamic Translation: Integrated with deep-translator for automated post-processing and translation into any supported language.

🛠 Tech Stack
Language: Python 3.10+

STT Engine: Faster-Whisper (tiny model with int8 quantization)

Audio I/O: SoundDevice (PortAudio wrapper), NumPy, Wave

Translation: Google Translate API via deep-translator

Concurrency: Threading & Queue

📦 Installation
1. System Dependencies
On Linux (Manjaro/Arch), ensure portaudio is installed for audio stream handling:

Bash

sudo pacman -S portaudio
2. Python Environment
Clone the repository and install the required dependencies:

Bash

git clone https://github.com/serikov-dias/voice-translator-ai.git
cd voice-translator-ai
pip install -r requirements.txt
⚙️ Configuration & Usage
The engine prompts for a target language code (e.g., en, es, ru) upon startup.

Bash

python ai2.py
Technical Workflow:
Audio Ingest: sounddevice captures 16kHz mono audio.

Queue Management: Raw PCM data is buffered into a thread-safe queue.

STT Processing: Every 5 seconds, the buffer is converted to a .wav chunk and fed into the WhisperModel.

NMT (Translation): The transcribed segments are cleaned and passed through the translation layer.

🏗 Roadmap
[ ] Implement PostgreSQL integration for persistent conversation logging.

[ ] Add Docker support for containerized deployment.

[ ] Migrate from temporary .wav files to in-memory byte streams (BytesIO) for better I/O performance.

*Authors: *
*Me*
