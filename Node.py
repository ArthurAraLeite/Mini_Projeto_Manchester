class Nodetree():

    def __init__(self, asking=None, no=None, yes=None):
        self.asking = asking
        self.no = no
        self.yes = yes

    def is_leaf(self):
        return self.asking is None

class DecisionTree:

    def make_tree():
        red = Nodetree(asking=None)
        red.color = "Red"

        orange = Nodetree(asking=None)
        orange.color = "Orange"

        yellow = Nodetree(asking=None)
        yellow.color = "Yellow"

        green = Nodetree(asking=None)
        green.color = "Green"

        #Perguntas
        intense_pain = Nodetree("Is the patient in intense pain?", yes=yellow, no=green)
        concious = Nodetree("Is the patient awake?", yes=intense_pain, no=orange)
        breathing = Nodetree("Is the patient breathing?", yes=concious, no=red)

        return breathing
    
    def screening(tree):
        current = tree
        while not current.is_leaf():
            answer = input(f"{current.asking} (y/n): ").strip().lower()
            if answer == 'y':
                current = current.yes
            elif answer == 'n':
                current = current.no
            else:
                print("Please, reply with (y) or (n).")
        return current.color
if __name__ == "__main__":


    tree = Nodetree.make_tree()
#   color = Nodetree.screening(tree)
#    print(f"Final classification: {color}"
