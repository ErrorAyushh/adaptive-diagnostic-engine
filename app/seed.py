from app.db.mongodb import questions_collection

questions = [

{
"question_text":"Solve: 2x + 3 = 7",
"options":["1","2","3","4"],
"correct_answer":"2",
"difficulty":0.2,
"topic":"Algebra",
"tags":["linear"]
},

{
"question_text":"Solve: 5x = 20",
"options":["2","3","4","5"],
"correct_answer":"4",
"difficulty":0.3,
"topic":"Algebra",
"tags":["basic"]
},

{
"question_text":"Area of a square with side 4?",
"options":["12","16","8","20"],
"correct_answer":"16",
"difficulty":0.3,
"topic":"Geometry",
"tags":["area"]
},

{
"question_text":"Synonym of 'Rapid'",
"options":["Slow","Fast","Weak","Soft"],
"correct_answer":"Fast",
"difficulty":0.4,
"topic":"Vocabulary",
"tags":["synonym"]
},

{
"question_text":"Perimeter of rectangle (l=5,w=3)?",
"options":["16","15","10","8"],
"correct_answer":"16",
"difficulty":0.4,
"topic":"Geometry",
"tags":["perimeter"]
},

{
"question_text":"10% of 200?",
"options":["10","20","30","40"],
"correct_answer":"20",
"difficulty":0.2,
"topic":"Quantitative Reasoning",
"tags":["percentage"]
},

{
"question_text":"Antonym of 'Expand'",
"options":["Grow","Spread","Contract","Increase"],
"correct_answer":"Contract",
"difficulty":0.5,
"topic":"Vocabulary",
"tags":["antonym"]
},

{
"question_text":"Solve: x^2 = 9",
"options":["3","-3","3 or -3","1"],
"correct_answer":"3 or -3",
"difficulty":0.6,
"topic":"Algebra",
"tags":["quadratic"]
},

{
"question_text":"Area of triangle (base=4 height=5)?",
"options":["10","20","15","12"],
"correct_answer":"10",
"difficulty":0.5,
"topic":"Geometry",
"tags":["triangle"]
},

{
"question_text":"Mean of 2,4,6,8?",
"options":["4","5","6","7"],
"correct_answer":"5",
"difficulty":0.4,
"topic":"Quantitative Reasoning",
"tags":["average"]
},

{
"question_text":"Synonym of 'Obvious'",
"options":["Hidden","Clear","Dark","Silent"],
"correct_answer":"Clear",
"difficulty":0.3,
"topic":"Vocabulary",
"tags":["synonym"]
},

{
"question_text":"Solve: 3x + 6 = 12",
"options":["1","2","3","4"],
"correct_answer":"2",
"difficulty":0.3,
"topic":"Algebra",
"tags":["linear"]
},

{
"question_text":"What is 15% of 100?",
"options":["10","15","20","25"],
"correct_answer":"15",
"difficulty":0.2,
"topic":"Quantitative Reasoning",
"tags":["percentage"]
},

{
"question_text":"Antonym of 'Ancient'",
"options":["Old","Modern","Past","Historic"],
"correct_answer":"Modern",
"difficulty":0.4,
"topic":"Vocabulary",
"tags":["antonym"]
},

{
"question_text":"Diagonal of square side 1?",
"options":["1","√2","2","3"],
"correct_answer":"√2",
"difficulty":0.7,
"topic":"Geometry",
"tags":["diagonal"]
}

]

questions_collection.insert_many(questions)

print("Questions inserted successfully!")