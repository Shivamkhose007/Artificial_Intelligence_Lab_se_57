from experta import *
class StudentFacts(Fact):
    pass
class CareerExpertSystem(KnowledgeEngine):
    @Rule(StudentFacts(likes='Maths'), StudentFacts(likes='Physics'))
    def mechanical(self):
        print("Suggested Career Path: Mechanical Engineering")
    @Rule(StudentFacts(likes='Programming'), StudentFacts(likes='Maths'))
    def computer(self):
        print("Suggested Career Path: Computer Engineering")
    @Rule(StudentFacts(likes='Biology'), StudentFacts(likes='Chemistry'))
    def biotech(self):
        print("Suggested Career Path: Biotechnology")
    @Rule(StudentFacts(likes='Circuits'), StudentFacts(likes='Maths'))
    def electronics(self):
        print("Suggested Career Path: Electronics Engineering")
    @Rule(StudentFacts(likes='Programming'),StudentFacts(likes='AI'))
    def AIDS(self):
    	print("Suggested Carreer Path: Artifical Intelligence and Data Science")
    @Rule(StudentFacts(likes='Graphics'),StudentFacts(likes='Maths'))
    def mechanical(self):
    	print("Suggested Carreer Path: Mechanical Engineering")
    @Rule(StudentFacts(likes='Graphics'),StudentFacts(likes='Maths'),StudentFacts(likes='construction'))
    def Civil(self):
    	print("Suggested Carreer Path: Civil")
    @Rule(StudentFacts(likes='Maths'),StudentFacts(likes='Design'),StudentFacts(likes='Programming'),StudentFacts(likes='Machine learning'))
    def Ro_AI(self):
    	print("Suggested Carreer Path: Civil")
def main():
    engine = CareerExpertSystem()
    engine.reset()
    print("Welcome to the Career Path Expert System!\n")
    interests = input("Enter your interests separated by commas (e.g., Maths, Physics, Programming): ").split(',')
    for interest in interests:
        engine.declare(StudentFacts(likes=interest.strip()))
    engine.run()
if __name__ == "__main__":
    main()

