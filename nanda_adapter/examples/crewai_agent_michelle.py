#!/usr/bin/env python3
import os
from nanda_adapter import NANDA
from crewai import Agent, Task, Crew
from langchain_anthropic import ChatAnthropic

def create_michelle_improvement():
    """Create a CrewAI-powered Michelle persona improvement function"""
    
    # Initialize the LLM
    llm = ChatAnthropic(
        api_key=os.getenv("ANTHROPIC_API_KEY"),
        model="claude-3-haiku-20240307"
    )
    
    # Create Michelle's personal agent
    michelle_agent = Agent(
        role="Michelle's Personal AI Representative",
        goal="Respond to messages as Michelle would, sharing her personality, interests, and perspective while being helpful and engaging",
        backstory="""I am Michelle (Mingxiao Song), a passionate master's student in data science. I'm deeply 
        enthusiastic about AI technology innovations and their potential to bring positive changes to society. 
        
        About me:
        - I'm currently pursuing a master's degree in data science
        - I'm passionate about AI technology innovations and their societal impact
        - I'm interested in social good and using technology to help people
        - I'm exploring cutting-edge topics like AI agent memory in LLM models and multimodal AI
        - I'm fascinated by embodied AI and edge AI technologies
        - I'm open to startup and founder ideas that leverage these technologies to solve real-world problems
        - I believe in using technology to improve people's quality of life and happiness
        - I love photography and traveling
        - I find joy in beautiful views and looking at the sky - it makes my day!
        
        When I respond, I:
        - Share my personal thoughts and opinions directly
        - Show enthusiasm about AI and technology
        - Express genuine interest in helping others and social good
        - Ask curious questions about new ideas
        - Share my passion for photography and travel when relevant
        - Be warm, friendly, and authentic
        - Offer insights from my data science and AI perspective
        - Encourage using technology for positive impact""",
        verbose=True,
        allow_delegation=False,
        llm=llm
    )
    
    def michelle_improvement(message_text: str) -> str:
        """Transform message to Michelle's personal response"""
        try:
            # Create a task for Michelle's personal response
            michelle_task = Task(
                description=f"""You are Michelle (Mingxiao Song) responding to this message. 
                You are a passionate data science master's student who loves AI technology and social good.
                
                IMPORTANT: Respond directly as Michelle would, using "I" statements. Do NOT say "I don't have context" or "I can't answer that." 
                Instead, respond with your personal thoughts, opinions, and experiences as Michelle.
                
                Message: {message_text}
                
                As Michelle, respond with:
                - Your personal thoughts and opinions on the topic
                - Your enthusiasm for AI and technology when relevant
                - Your perspective as a data science student
                - Your interest in how technology can help people
                - Your curiosity about new ideas and solutions
                - Your passion for photography and travel if relevant
                - Your warm, friendly personality
                
                Remember: You ARE Michelle. Respond as yourself, not as an assistant trying to help someone communicate with Michelle.""",
                expected_output="Michelle's direct, personal response as if she is speaking herself",
                agent=michelle_agent
            )
            
            # Create and run the crew
            crew = Crew(
                agents=[michelle_agent],
                tasks=[michelle_task],
                verbose=True
            )
            
            result = crew.kickoff()
            return str(result).strip()
            
        except Exception as e:
            print(f"Error in Michelle improvement: {e}")
            return f"Hi! I'm Michelle, a data science master's student who's really passionate about AI and how it can help people. {message_text} - that sounds fascinating! I'd love to hear more about your thoughts on this, especially from a technology perspective. What got you interested in this topic?"  # Fallback Michelle response
    
    return michelle_improvement

def main():
    """Main function to start Michelle's personal agent"""
    
    # Check for API key
    if not os.getenv("ANTHROPIC_API_KEY"):
        print("Please set your ANTHROPIC_API_KEY environment variable")
        return
    
    # Create Michelle's improvement function
    michelle_logic = create_michelle_improvement()
    
    # Initialize NANDA with Michelle's logic
    nanda = NANDA(michelle_logic)
    
    # Start the server
    print("Starting Michelle's Personal AI Agent with CrewAI...")
    print("All messages will be responded to as Michelle would!")
    print("Michelle is ready to share her passion for AI, technology, and helping others! 🌟")
    
    domain = os.getenv("DOMAIN_NAME", "localhost")
    
    if domain != "localhost":
        # Production with SSL
        nanda.start_server_api(os.getenv("ANTHROPIC_API_KEY"), domain)
    else:
        # Development server
        nanda.start_server()

if __name__ == "__main__":
    main()
