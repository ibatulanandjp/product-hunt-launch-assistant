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

## Product Hunt Success Tips

The assistant incorporates proven Product Hunt strategies:

- **Optimal Launch Days**: Tuesday-Thursday typically perform best
- **Community Building**: Start building relationships 2-3 weeks before launch
- **Clear Messaging**: Benefit-focused taglines outperform feature lists
- **Authentic Stories**: Founder narratives and behind-the-scenes content drive engagement
- **Launch Day Engagement**: Consistent updates and responses maximize visibility

## Enhancement Opportunities

Based on the bedrock-agentcore-workshop, this can be enhanced with:

- **Lab 2**: Persistent memory to track launch progress across sessions
- **Lab 3**: Shared tools via AgentCore Gateway for team collaboration
- **Lab 4**: Production deployment with AgentCore Runtime and observability
- **Lab 5**: Web interface for easier access and team sharing

## 🏗️ Technical Architecture

This project demonstrates advanced AI agent architecture using cutting-edge AWS services and frameworks:

### System Architecture

```mermaid
graph TB
    subgraph "Client Layer"
        CLI[CLI Interface<br/>scripts/cli.py]
        WEB[Web Interface<br/>scripts/web.py]
        API[FastAPI Backend<br/>api/main.py]
    end
    
    subgraph "Core Agent Layer"
        AGENT[ProductHuntLaunchAgent<br/>src/agent.py]
        TOOLS[Product Hunt Tools<br/>src/tools/product_tools.py]
        MEMORY[Memory Integration<br/>src/helpers/memory.py]
    end
    
    subgraph "AWS Bedrock Services"
        BEDROCK[AWS Bedrock]
        CLAUDE[Claude 3.5 Haiku<br/>anthropic.claude-3-5-haiku-20241022-v1:0]
        STRANDS[Strands Agents Framework]
        AGENTCORE[AgentCore Memory<br/>Persistent Context Storage]
    end
    
    subgraph "Data Layer"
        ENV[Environment Variables<br/>.env]
        MEMORY_STORE[Memory Store<br/>User Preferences & Context]
    end
    
    CLI --> AGENT
    WEB --> API
    API --> AGENT
    AGENT --> TOOLS
    AGENT --> MEMORY
    AGENT --> STRANDS
    STRANDS --> BEDROCK
    BEDROCK --> CLAUDE
    MEMORY --> AGENTCORE
    AGENTCORE --> MEMORY_STORE
    AGENT --> ENV
```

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
- **API Layer**: RESTful endpoints for integration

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

### Advanced Features Implemented

#### 🔄 **Streaming Responses**
- Real-time token streaming for better UX
- WebSocket-like experience over HTTP
- Progressive response building

#### 🎯 **Context-Aware Interactions**
- Memory persistence across sessions
- User preference learning
- Product-specific context retention

#### 🛠️ **Tool Integration**
- Seamless tool calling within agent conversations
- Error handling and fallback mechanisms
- Tool result processing and formatting

#### 🔐 **Security & Configuration**
- Environment-based configuration
- AWS credential management
- Secure memory storage

## 🚀 Technical Implementation Highlights

### **Strands Agents Framework Integration**
This project demonstrates advanced usage of AWS's Strands Agents framework:

```python
# Agent initialization with custom tools and memory hooks
self.agent = Agent(
    model=self.model,
    tools=[
        generate_launch_timeline,
        generate_marketing_assets,
        research_top_launches,
    ],
    system_prompt=self.system_prompt,
    hooks=[self.memory_hooks],  # Memory integration
)
```

### **AgentCore Memory Implementation**
Persistent memory system for maintaining context across sessions:

```python
# Memory hooks for automatic context management
self.memory_hooks = get_memory_hooks(self.user_id, self.session_id)

# Seeding memory with product information
def seed_product_memory(self, product_data: dict) -> bool:
    return seed_product_memory(
        memory_id=self.memory_hooks.memory_id,
        actor_id=self.user_id,
        product_data=product_data
    )
```

### **Real-time Streaming Implementation**
WebSocket-like streaming over HTTP for better user experience:

```python
# Streaming response generation
async def generate_response():
    for chunk in agent_instance.chat_stream(request.message):
        yield f"data: {json.dumps(chunk)}\n\n"
        await asyncio.sleep(0.02)  # Realistic streaming delay
```

### **Multi-Interface Architecture**
Consistent entry points across different interfaces:

- **CLI**: Direct agent interaction (`scripts/cli.py`)
- **Web**: FastAPI application with streaming (`scripts/web.py`)
- **API**: RESTful endpoints for integration (`api/main.py`)

## 🎯 Key Technical Achievements

1. **Production-Ready Agent Architecture**: Scalable, maintainable agent system using AWS best practices
2. **Persistent Memory Integration**: Context-aware interactions that remember user preferences and product details
3. **Real-time Streaming**: WebSocket-like experience over HTTP for responsive user interactions
4. **Tool Orchestration**: Seamless integration of custom tools within agent conversations
5. **Multi-Interface Support**: Consistent experience across CLI, web, and API interfaces
6. **AWS Cloud Integration**: Full utilization of AWS Bedrock and managed AI services

## 🤝 Contributing

We welcome contributions! Please see our [Contributing Guidelines](CONTRIBUTING.md) for details on how to:
- Report bugs
- Suggest new features
- Submit pull requests
- Set up the development environment

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

### **Core Technologies**
- **AWS Bedrock**: Managed AI services and model hosting
- **Anthropic Claude 3.5 Haiku**: Advanced language model for reasoning and generation
- **Strands Agents**: AWS framework for production-ready AI agent development
- **AgentCore Memory**: Persistent memory system for context retention

### **Frameworks & Libraries**
- **FastAPI**: Modern web framework for building APIs
- **Pydantic**: Data validation and settings management
- **Boto3**: AWS SDK for Python
- **Python-dotenv**: Environment variable management

### **Inspiration**
- Successful Product Hunt launches and strategies
- AWS AI/ML best practices and patterns
- Modern agent architecture patterns

## 📞 Support

- 🐛 **Bug Reports**: [Open an issue](https://github.com/ibatulanandjp/product-hunt-launch-assistant/issues)
- 💡 **Feature Requests**: [Start a discussion](https://github.com/ibatulanandjp/product-hunt-launch-assistant/discussions)
- 📧 **Questions**: [Contact us](mailto:atulanand.jp@gmail.com)

---

⭐ **Star this repo if you find it helpful!**