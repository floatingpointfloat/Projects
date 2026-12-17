while True:	
	code = input('\n'"Enter code: ")
	#example: +++++++++[->++++++++<]+++++++++[->>++++++++<<]>>+<.>. = prints HI
	
	cells = [0]
	cell_index = 0
	
	user_input = []
	
	loop_table = {}
	loop_stack = []
	
	for ip, instruction in enumerate(code):
	    if instruction == '[':
	        loop_stack.append(ip)
	    if instruction == ']':
	        if not loop_stack:
	            raise SyntaxError("Unmatched ]")
	        loop_beginning_index = loop_stack.pop()
	        loop_table[loop_beginning_index] = ip
	        loop_table[ip] = loop_beginning_index
	
	if loop_stack:
	    raise SyntaxError("Unmatched [")
	
	ip = 0
	while ip < len(code):
	    current_instruction = code[ip]
	
	    if current_instruction == '+':
	        cells[cell_index] += 1
	        if cells[cell_index] == 256:
	            cells[cell_index] = 0
	    elif current_instruction == '-':
	        cells[cell_index] -= 1
	        if cells[cell_index] == -1:
	            cells[cell_index] = 255
	    elif current_instruction == '<':
	        cell_index -= 1
	        if cell_index < 0:
	            raise IndexError("Negative cell index")
	    elif current_instruction == '>':
	        cell_index += 1
	        if cell_index == len(cells):
	            cells.append(0)
	    elif current_instruction == '.':
	        print(chr(cells[cell_index]), end='')
	    elif current_instruction == ',':
	        if user_input == []:
	        	print("Requesting input: ")
	        	user_input = list(input() + "\n")
	        cells[cell_index] = ord(user_input.pop(0))
	    elif current_instruction == '[':
	        if not cells[cell_index]:
	            ip = loop_table[ip]
	    elif current_instruction == ']':
	        if cells[cell_index]:
	            ip = loop_table[ip]
	
	    ip += 1