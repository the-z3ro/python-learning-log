import datetime
import time
import json

date01 = datetime.datetime.now().strftime("%d %B %Y").lower().strip().replace(" ","")
time01 = time.strftime("%I.%M.%S %p")

dupli = 1
def j_memory(in01, out01):
	global dupli
	# now_time = time.strftime("%I.%M.%S")

	fily = "M:/E_codes/7.Python_codes/python_base_2/files_and_exceptions/sample.json"


	with open(fily, "r") as reader:
		a = reader.read()
		
	dict1 = json.loads(a)   

	if date01 in dict1:
		if time01 in dict1[date01]:
			if in01 in dict1[date01][time01]:
				dict1[date01][time01][f"{in01} ({dupli})"]=out01
				dupli = dupli + 1
			else:
				dict1[date01][time01][in01]=out01

		else:
			dict1[date01][time01]={in01:out01}

	else:
		dict1[date01]={time01:{in01:out01}}

	final_dict = json.dumps(dict1, indent=4)

	with open(fily, 'w') as writer:
		writer.write(final_dict)