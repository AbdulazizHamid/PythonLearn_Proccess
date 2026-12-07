import random
#create 35 different quizzes
#create 50 mcq for each quiz in random order
#Provide the correct answer and three random wrong answer for each question, in random order
#Writes the quizzes to 35 text files
#Writes the asnwer keys to 35 text files
capitals = {'Alabama': 'Montgomery', 'Alaska': 'Juneau', 'Arizona': 'Phoenix',
'Arkansas': 'Little Rock', 'California': 'Sacramento', 'Colorado': 'Denver',
'Connecticut': 'Hartford', 'Delaware': 'Dover', 'Florida': 'Tallahassee',
'Georgia': 'Atlanta', 'Hawaii': 'Honolulu', 'Idaho': 'Boise', 'Illinois':
'Springfield', 'Indiana': 'Indianapolis', 'Iowa': 'Des Moines', 'Kansas':
'Topeka', 'Kentucky': 'Frankfort', 'Louisiana': 'Baton Rouge', 'Maine':
'Augusta', 'Maryland': 'Annapolis', 'Massachusetts': 'Boston', 'Michigan':
'Lansing', 'Minnesota': 'Saint Paul', 'Mississippi': 'Jackson', 'Missouri':
'Jefferson City', 'Montana': 'Helena', 'Nebraska': 'Lincoln', 'Nevada':
'Carson City', 'New Hampshire': 'Concord', 'New Jersey': 'Trenton', 
'New Mexico': 'Santa Fe', 'New York': 'Albany', 'North Carolina': 'Raleigh',
'North Dakota': 'Bismarck', 'Ohio': 'Columbus', 'Oklahoma': 'Oklahoma City',
'Oregon': 'Salem', 'Pennsylvania': 'Harrisburg', 'Rhode Island': 'Providence',
'South Carolina': 'Columbia', 'South Dakota': 'Pierre', 'Tennessee':
'Nashville', 'Texas': 'Austin', 'Utah': 'Salt Lake City', 'Vermont':
'Montpelier', 'Virginia': 'Richmond', 'Washington': 'Olympia', 
'West Virginia': 'Charleston', 'Wisconsin': 'Madison', 'Wyoming': 'Cheyenne'}

for quizNum in range(35):
    filequiz = open('Capitalquiz%s.txt' % (quizNum +1),'w')
    fileanswers = open('Capitalanswer%s.txt' % (quizNum + 1),'w' )
    filequiz.write('Name:\n\nDate:\n\nPeriod\n\n')
    filequiz.write((' '*20)+'Capital_Quiz Form %s' % (quizNum+1))
    filequiz.write('\n\n')

    state = list(capitals.keys())
    random.shuffle(state)

    for quistionNum in range(50):
        CorrectAnswer = capitals[state[quistionNum]]
        WrongAnswer = list(capitals.values())
        del WrongAnswer[WrongAnswer.index(CorrectAnswer)]
        WrongAnswer = random.sample(WrongAnswer,3)
        AnswerOptions = WrongAnswer + [CorrectAnswer]
        random.shuffle(AnswerOptions)
        filequiz.write('%s. What is the capital of %s?\n' % (quistionNum+1,state[quistionNum]))

        for i in range (4):
            filequiz.write('%s. %s\n' % ('ABCD'[i],AnswerOptions[i]))
        filequiz.write('\n')

        fileanswers.write('%s. %s\n' % (quistionNum+1 , 'ABCD'[AnswerOptions.index(CorrectAnswer)]))

    filequiz.close()
    fileanswers.close()



