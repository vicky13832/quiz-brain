class QuizBrain:
    def __init__(self,q_list):
        self.q_no=0
        self.score=0
        self.q_list=q_list
    def s_h_q(self):
        return self.q_no<len(self.q_list)
    def ret(self):
        q=self.q_list[self.q_no].text
        a=self.q_list[self.q_no].answer
        self.q_no+=1
        ans=input(f"Q{self.q_no}: {q} (True/False)")
        self.c_a(ans,a)
    def c_a(self,ans,a):
        if(ans.lower()==a.lower()):
            self.score+=1
            print(f"You got it right\nScore: {self.score}/{self.q_no}\n")
        else:
            print(f"Wrong answer\nScore: {self.score}/{self.q_no}\n")
        if(self.q_no==len(self.q_list)):
            print(f"Final Score: {self.score}/{len(self.q_list)}")
