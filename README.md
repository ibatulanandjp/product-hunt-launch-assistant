# 🚀 Product Hunt Launch Assistant

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![AWS Bedrock](https://img.shields.io/badge/AWS-Bedrock-orange.svg)](https://aws.amazon.com/bedrock/)
[![Claude 3.5 Haiku](https://img.shields.io/badge/Claude-3.5%20Haiku-purple.svg)](https://www.anthropic.com/)

An AI-powered Product Hunt launch assistant built on AWS Bedrock using the Strands Agents framework and Claude 3.5 Haiku. This project showcases advanced AI agent architecture, persistent memory integration, and production-ready tool orchestration for Product Hunt Launch success.

![Product Hunt Launch Assistant](docs/assets/1.%20New%20Product%20Launch%20Plan.png)
*AI-powered launch planning with comprehensive timeline generation*

## 🎯 What This Project Demonstrates

This repository showcases expertise in:
- **Advanced AI Agent Architecture** using AWS Bedrock and Strands Agents
- **Persistent Memory Systems** with AgentCore Memory integration
- **Production-Ready Tool Orchestration** with custom Product Hunt tools
- **Multi-Interface Applications** (CLI + Web + API)
- **Real-time Streaming** and context-aware interactions
- **AWS Cloud Integration** with managed AI services

## ✨ Features

### 🎨 **User Interface & Experience**

![Web Interface](docs/assets/5.%20Assistant%20Chat%20Interface.png)
*Interactive web interface with real-time streaming responses*

![Product Analysis](docs/assets/2.%20Analyze.png)
*Comprehensive product analysis with AI-powered insights*

### 🛠️ **Core Functionality**

- 🗓️ **Launch Timeline Generation**: Create comprehensive launch plans with tasks, deadlines, and milestones
- 📝 **Marketing Asset Creation**: Generate taglines, descriptions, tweets, and promotional content
- 🔍 **Competitive Research**: Analyze successful launches and identify strategic opportunities
- 👥 **Hunter Recommendations**: Find and connect with relevant Product Hunt hunters
- 🎯 **Strategic Guidance**: Get tactical advice based on proven Product Hunt success patterns

### 🧠 **Advanced AI Capabilities**

![Memory Integration](docs/assets/7.%20Memory%20for%20Product%20Context.png)
*Persistent memory system maintaining context across sessions*

- 💬 **Multi-Interface Support**: CLI, web, and API interfaces for different use cases
- 🧠 **Memory Integration**: Persistent memory to track your launch progress across sessions
- 🔄 **Real-time Streaming**: Live response generation for better user experience
- 🎯 **Context-Aware Interactions**: AI remembers your product details and preferences

## 📋 Prerequisites

- 🏗️ AWS account with Bedrock access
- 🐍 Python 3.10+
- 🔑 AWS CLI configured with proper credentials
- 🤖 Anthropic Claude 3.5 Haiku enabled in Amazon Bedrock

## 🚀 Quick Start

### Option 1: Automatic Setup (Recommended)

1. **Clone the repository:**
```bash
git clone https://github.com/ibatulanandjp/product-hunt-launch-assistant.git
cd product-hunt-launch-assistant
```

2. **Run the setup script:**
```bash
python setup.py
```

This will:
- ✅ Install all dependencies
- ✅ Test your AWS credentials
- ✅ Verify Bedrock access
- ✅ Confirm Claude 3.5 Haiku availability

### Option 2: Manual Setup

1. **Install dependencies:**
```bash
pip install -r requirements.txt
```

2. **Configure AWS credentials:**
```bash
cp .env.example .env
# Edit .env with your AWS credentials
```

3. **Verify setup:**
```bash
python scripts/cli.py
```

## Usage Options

### 🌐 Web Interface (Recommended)

Run the web application:
```bash
python scripts/web.py
```

Then open your browser to:
- **Web App**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs
- **API Reference**: http://localhost:8000/redoc

### 💬 Command Line

Run the agent in CLI mode:
```bash
python scripts/cli.py
```

## Usage

### Interactive Mode

Run the agent in interactive chat mode:

```bash
python scripts/cli.py
```

## Project Structure

```
project/
├── scripts/               # Entry point scripts
│   ├── __init__.py
│   ├── cli.py            # CLI interface
│   └── web.py            # Web interface
├── requirements.txt        # Dependencies
├── api/                   # FastAPI backend
│   ├── __init__.py
│   ├── main.py           # FastAPI app
│   └── models.py         # Pydantic models
├── src/                   # Core agent code
│   ├── agent.py          # Product Hunt launch assistant
│   ├── tools/            # Tool implementations
│   │   ├── __init__.py
│   │   └── product_tools.py  # Product Hunt launch tools
│   └── helpers/          # Utility functions
│       ├── __init__.py
│       └── utils.py
├── templates/             # HTML templates
│   └── index.html        # Main web interface
├── static/               # Static assets
│   └── app.js           # Frontend JavaScript
└── README.md
```

## 🛠️ Available Tools

The agent is equipped with specialized Product Hunt tools built using the Strands framework:

### 1. **Timeline Generation Tool**
```python
generate_launch_timeline(
    product_name: str,
    product_type: str, 
    launch_date: str,
    additional_notes: str = ""
) -> Dict[str, Any]
```
- Creates comprehensive launch plans with task dependencies
- Calculates optimal timing based on launch date
- Generates milestone tracking and success criteria

![Timeline Generation](docs/assets/6.%20Plan%20Product%20Launch.png)
*AI-generated launch timeline with detailed task breakdown*

### 2. **Marketing Asset Creation Tool**
```python
generate_marketing_assets(
    product_name: str,
    elevator_pitch: str,
    target_audience: str,
    tone: str = "professional"
) -> Dict[str, Any]
```
- Generates multiple tagline variations
- Creates platform-specific content (Twitter, LinkedIn, etc.)
- Adapts tone and messaging for target audience

![Asset Generation](docs/assets/4.%20Generate%20Assets.png)
*Automated marketing asset generation with multiple variations*

### 3. **Competitive Research Tool**
```python
research_top_launches(
    product_category: str,
    target_audience: str,
    budget_range: str = ""
) -> Dict[str, Any]
```
- Analyzes successful launches in your category
- Identifies key success factors and patterns
- Recommends relevant hunters and strategies

![AI Response](docs/assets/3.%20AI%20Response.png)
*AI-powered competitive analysis and strategic recommendations*

## Example Queries

- "Help me create a launch timeline for my SaaS product launching next Tuesday"
- "Generate marketing assets for my productivity app targeting remote workers"
- "Research successful AI tool launches and find relevant hunters"
- "What's the best day to launch and how should I prepare?"
- "Create compelling taglines for my design tool"


## 🏗️ Technical Architecture

This project demonstrates advanced AI agent architecture using cutting-edge AWS services and frameworks:

### System Architecture

![Technical Architecture](docs/assets/technical-architecture.png)

**Architecture Overview:**
- **Client Layer**: Multiple interfaces (CLI, Web, API) for different use cases
- **Core Agent Layer**: ProductHuntLaunchAgent with custom tools and memory integration
- **AWS Bedrock Services**: Claude 3.5 Haiku model with Strands Agents framework
- **Memory System**: AgentCore Memory for persistent context storage
- **Data Layer**: Environment configuration and user context storage

**Data Flow:**
1. User interacts via CLI/Web/API interface
2. Request flows to ProductHuntLaunchAgent
3. Agent uses Strands framework to call Claude 3.5 Haiku
4. Custom tools generate Product Hunt-specific responses
5. Memory system maintains context across sessions
6. Streaming responses provide real-time user feedback

### Key Technical Components

#### 🤖 **Strands Agents Framework**
- **Purpose**: AWS's framework for building production-ready AI agents
- **Implementation**: Used for agent orchestration, tool management, and streaming responses
- **Benefits**: Scalable, production-ready, AWS-native integration

#### 🧠 **AgentCore Memory Integration**
- **Purpose**: Persistent memory system for maintaining context across sessions
- **Features**: 
  - User preference storage
  - Semantic memory for product context
  - Session-based conversation tracking
- **Implementation**: `src/helpers/memory.py` with hooks integration

#### 🔧 **Custom Product Hunt Tools**
- **Timeline Generation**: AI-powered launch planning with task dependencies
- **Marketing Asset Creation**: Automated content generation for various platforms
- **Competitive Research**: Market analysis and hunter recommendations

#### 🌐 **Multi-Interface Architecture**
- **CLI Interface**: Direct agent interaction for developers
- **Web Interface**: User-friendly FastAPI application

### Technical Stack

| Component | Technology | Purpose |
|-----------|------------|---------|
| **AI Model** | Claude 3.5 Haiku | Core language understanding and generation |
| **Agent Framework** | Strands Agents | Agent orchestration and tool management |
| **Memory System** | AgentCore Memory | Persistent context and user preferences |
| **Backend** | FastAPI | Web API and real-time streaming |
| **Frontend** | HTML/CSS/JS | Interactive web interface |
| **Cloud Platform** | AWS Bedrock | Managed AI services |
| **Language** | Python 3.10+ | Core development language |
| **Deployment** | Local/Container | Flexible deployment options |

## Hackthon

This project was built as part of the AWS AI Agent hackathon held at AWS Startup Loft, Tokyo.

Here's a picture from that day :)

![Hackathon Picture](docs/assets/aws-ai-agent-hackathon.jpg)


## 🤝 Contributing

Please see our [Contributing Guidelines](CONTRIBUTING.md) for details.

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 📞 Support

- 🐛 **Bug Reports**: [Open an issue](https://github.com/ibatulanandjp/product-hunt-launch-assistant/issues)
- 💡 **Feature Requests**: [Start a discussion](https://github.com/ibatulanandjp/product-hunt-launch-assistant/discussions)

---

⭐ **Star this repo if you find it helpful!**