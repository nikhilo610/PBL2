"""
Structure of values array: [state, organ, # of free ligands]
State: "E" (effective), "S" (suppressed), "M" (memory), "ED" (effective+drug complex)
Organ: "T" (tumor), "P" (plasma), "S" (spleen), "LN" (lymph node)
"""
import random
totalnumofcells = 10
cells = {}

def populate_cells(cell_dict, total_cells):
    for i in range(total_cells):
        cell_dict[i] = [i, 2]
		
#def initial_organ_distribution(tumor_percentage, plasma_percentage, spleen_percentage, lymph_percentage):
      #implement here
      
#populate_cells(cells, totalnumofcells)

def shift_organ(cells):
    prob = random.random() # gives random float between 0.0 and 1.0 
    for k, v in cells.items():
        if v[2] == 'T': # this means the cell is in tumor
            if prob < 0.6: #60% chance to move to plasma
                v[2] = 'P' # move cell to plasma
        if v[2] == 'P':
            if prob < 0.2: #20% chance to move to tumor
                v[2] = 'T' # move cell to tumor
            elif prob >= 0.2 and prob < 0.5: #30% chance to move to spleen
                v[2] = 'S' # move cell to spleen
            elif prob >= 0.5 and prob < 0.9: #40% chance to move to lymph node
                v[2] = 'LN' # move cell to lymph node
        if v[2] == 'S':
            if prob < 0.3: #30% chance to move to plasma
                v[2] = 'P' # move cell to plasma
        if v[2] == 'LN':
            if prob < 0.4: #40% chance to move to plasma
                v[2] = 'P' # move cell to plasma
            
            





if __name__ == "__main__": 
    for k, v in cells.items():
        print(f"ID {k}: {v}")

