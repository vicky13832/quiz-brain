from question_model import Question
from data import question_data
from quiz_brain import QuizBrain
#print(Question,question_data)
q_bank=[]
for k in question_data:
   q_q=k["text"]
   q_a=k["answer"]
   q_o=Question(q_q,q_a)
   q_bank.append(q_o)
q_brain=QuizBrain(q_bank)
while(q_brain.s_h_q()):
    q_brain.ret()
