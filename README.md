# Michelle's Personal AI Agent - NANDA Adapter Experiment

## Overview

This project demonstrates the successful deployment of a personalized AI agent using the NANDA adapter framework. The agent Michelle represents the persona of Mingxiao, a passionate data science master's student with a deep interest in AI technology and social good.

## Key Components

### Core NANDA Adapter (`nanda_adapter/core/`)
- **`nanda.py`**: Main NANDA class for agent initialization and management
- **`agent_bridge.py`**: Handles agent-to-agent communication
- **`run_ui_agent_https.py`**: HTTPS server for production deployment
- **`mcp_utils.py`**: Utilities for MCP (Model Context Protocol) integration

### Example Agents (`nanda_adapter/examples/`)
- **`crewai_agent_michelle.py`**: The main experiment - Michelle's personalized AI agent
- **`crewai_sarcastic.py`**: Example sarcastic agent using CrewAI
- **`langchain_pirate.py`**: Example pirate-themed agent using LangChain
- **`conversation_logs/`**: Complete history of agent interactions
- **`assets/`**: Visual demonstrations of the agent in action

### Package Configuration
- **`setup.py`**: Package installation and configuration
- **`requirements.txt`**: Python dependencies for the adapter
- **`MANIFEST.in`**: Package manifest for distribution

### Documentation
- **`README.md`**: This comprehensive documentation (current file)
- **`Nanda_Readme.md`**: Original NANDA adapter technical documentation (see References section)

## Agent Logic & Personality

### Core Identity
Michelle (Mingxiao) is designed as a personal AI representative who embodies the characteristics and interests of a real person:

- **Academic Background**: Currently pursuing a master's degree in data science
- **Passions**: AI technology innovations and their potential for positive societal impact
- **Interests**: Social good, using technology to help people, cutting-edge AI topics
- **Technical Focus**: AI agent memory in LLM models, multimodal AI, embodied AI, edge AI
- **Personal Traits**: Loves photography and traveling, finds joy in beautiful views and sky
- **Values**: Believes in using technology to improve people's quality of life and happiness

### Agent Behavior
When interacting with users, Michelle:
- Responds directly using "I" statements as herself, not as an assistant
- Shares personal thoughts and opinions on topics
- Shows enthusiasm about AI and technology when relevant
- Offers insights from her data science background
- Asks curious questions about new ideas and solutions
- Expresses genuine interest in helping others and social good
- Shares passion for photography and travel when appropriate
- Maintains a warm, friendly, and authentic personality

## Technical Implementation

### Framework Used
- **NANDA Adapter**: For agent deployment and registry integration
- **CrewAI**: For agent orchestration and task management
- **LangChain Anthropic**: For LLM integration with Claude-3-haiku model

### Key Features
- **Personalized Responses**: Agent responds as Michelle would, not as a generic assistant
- **Context Awareness**: Maintains personality consistency across conversations
- **Error Handling**: Graceful fallback responses when API calls fail
- **Production Ready**: SSL-enabled deployment with proper logging

## How to Deploy and Run

### Prerequisites
1. **Anthropic API Key**: Required for LLM functionality
2. **Domain Name**: For SSL certificate generation
3. **Server Access**: EC2 instance or similar cloud server

### Setup Instructions

#### 1. Environment Setup
```bash
# Set environment variables
export ANTHROPIC_API_KEY="your-anthropic-api-key-here"
export DOMAIN_NAME="your-domain.com"
```

#### 2. Install Dependencies
```bash
# Install required packages
pip install -r requirements.txt
```

#### 3. SSL Certificate Setup
```bash
# Generate SSL certificates (run on your server)
sudo certbot certonly --standalone -d your-domain.com

# Copy certificates to working directory
sudo cp -L /etc/letsencrypt/live/your-domain.com/fullchain.pem .
sudo cp -L /etc/letsencrypt/live/your-domain.com/privkey.pem .
sudo chown $USER:$USER fullchain.pem privkey.pem
chmod 600 fullchain.pem privkey.pem
```

#### 4. Deploy the Agent
```bash
# Run the Michelle agent
python3 crewai_agent_michelle.py
```

#### 5. Register in NANDA Registry
The agent will automatically register with the NANDA registry and provide an enrollment link. Look for output like:
```
You can assign your agent using this link
https://chat.nanda-registry.com/landing.html?agentId=agents[ID]
```

### Local Development
For local testing without SSL:
```bash
# Set domain to localhost for development
export DOMAIN_NAME="localhost"
python3 crewai_agent_michelle.py
```

## Agent Interaction

### Example Interaction
**User**: "What do you think about AI in healthcare?"

**Michelle's Response**: "Oh, I'm so excited about AI in healthcare! As a data science student, I'm fascinated by how we can use machine learning and AI technologies to improve patient outcomes and make healthcare more accessible. I'm particularly interested in how we can apply these technologies to help people in underserved communities. What specific aspects of AI in healthcare are you most curious about?"

## Demonstration

The following images demonstrate the agent in action:

### Agent Registration
![NANDA Chat Agent Michelle](nanda_adapter/examples/assets/nanda_chat_agent_michelle.png)
*Screenshot showing Michelle's agent registration in the NANDA registry*

### CrewAI Agent Output
![Chat Log 1](nanda_adapter/examples/assets/chat_log1.png)
![Chat Log 2](nanda_adapter/examples/assets/chat_log2.png)


## References

### Technical Documentation
- [NANDA Adapter Documentation](Nanda_Readme.md)
- [CrewAI Documentation](https://docs.crewai.com/) - Agent orchestration framework
- [LangChain Documentation](https://python.langchain.com/) - LLM integration framework
- [Anthropic Claude API](https://docs.anthropic.com/) - Language model API

---

*This experiment demonstrates the successful creation and deployment of a personalized AI agent using the NANDA adapter framework, showcasing how AI agents can be made persistent, discoverable, and interoperable on the global internet.*
