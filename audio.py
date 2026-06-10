import pyttsx3
engine=pyttsx3.init()
engine.setProperty('rate',200)
print("==============Audio is Playing==============")
text="Hello, I am your assistant. How can I help you? Artificial Intelligence is transforming the world in many ways. It helps people solve problems, automate tasks, and make better decisions. Today, AI is used in healthcare, education, finance, transportation, and many other industries. Machine learning is a branch of artificial intelligence that enables computers to learn from data without being explicitly programmed. Deep learning, a subset of machine learning, uses neural networks to process complex patterns and information. Technology continues to evolve rapidly, creating new opportunities for innovation and growth. Learning new skills and adapting to change are essential for success in the modern world. The future of technology is exciting, with advancements in artificial intelligence, cloud computing, cybersecurity, and robotics. These technologies have the potential to improve lives and create a better future for everyone. Thank you for listening."
engine.say(text)
engine.runAndWait()
