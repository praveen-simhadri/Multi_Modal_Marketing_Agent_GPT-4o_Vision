# Multi-Modal Marketing Agent (GPT-4o Vision)

## 🚀 Business Value
Content creation is the bottleneck for e-commerce scaling. This agent uses **Computer Vision (GPT-4o)** to analyze product imagery and autonomously generate cross-platform marketing assets (Instagram, LinkedIn, SEO) in real-time. This reduces "Time-to-Market" for new product launches by 99%.

## 🛠️ Tech Stack
- **GPT-4o Vision Capabilities** (Multi-modal inference)
- **Base64 Image Processing** (API Payload construction)
- **Python** (Automation logic)
- **Structured Prompting** (JSON output enforcement)

## 📸 How it Works
1. **Ingest:** Script accepts raw image files (JPG/PNG).
2. **Encode:** Converts binary image data to Base64 strings.
3. **Analyze:** GPT-4o identifies product features, lighting, and context.
4. **Generate:** Produces platform-specific copy (Instagram vs. LinkedIn).

## 💻 Usage
1. Place a product image named `product.jpg` in the root folder.
2. Run `python vision_agent.py`.
3. Receive JSON-formatted marketing copy.