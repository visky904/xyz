import networkx as nx
import matplotlib.pyplot as plt

class LearningPathAI:
    """
    An AI to recommend personalized learning paths based on a knowledge graph.
    """

    def __init__(self, topics, prerequisites):
        """
        Initializes the AI with the course structure.
        
        Args:
            topics (dict): A dictionary of topic_id -> {name, difficulty}.
            prerequisites (list): A list of tuples (A, B) where A is a prerequisite for B.
        """
        self.topics = topics
        self.knowledge_graph = nx.DiGraph()
        self.knowledge_graph.add_nodes_from(topics.keys())
        self.knowledge_graph.add_edges_from(prerequisites)

    def get_recommendation(self, mastered_topics):
        """
        Generates the next topic recommendation for a student.

        Args:
            mastered_topics (set): A set of topic_ids that the student has mastered.

        Returns:
            str: The ID of the recommended topic, or None if the path is complete.
        """
      
        unmastered_topics = set(self.topics.keys()) - mastered_topics

        if not unmastered_topics:
            return None 

        eligible_topics = []
        for topic_id in unmastered_topics:
            
            prereqs = set(self.knowledge_graph.predecessors(topic_id))
            
           
            if prereqs.issubset(mastered_topics):
                eligible_topics.append(topic_id)

        if not eligible_topics:
           
            for topic_id in unmastered_topics:
                if not any(self.knowledge_graph.predecessors(topic_id)):
                     eligible_topics.append(topic_id)


        if not eligible_topics:
             return None 

       
        eligible_topics.sort(key=lambda topic_id: self.topics[topic_id]['difficulty'])
        
        return eligible_topics[0]

    def visualize_graph(self):
        """
        Creates and displays a visualization of the knowledge graph.
        """
        plt.figure(figsize=(12, 8))
        pos = nx.spring_layout(self.knowledge_graph, k=0.9)
        
       
        labels = {topic_id: self.topics[topic_id]['name'] for topic_id in self.knowledge_graph.nodes()}
        
        nx.draw(self.knowledge_graph, pos, with_labels=True, labels=labels,
                node_size=3000, node_color='skyblue', font_size=10, 
                font_weight='bold', arrows=True, arrowsize=20)
        
        plt.title("Learning Path Knowledge Graph")
        plt.show()


def simulate_learning():
    """
    A simple command-line simulation to demonstrate the AI.
    """
   
    topics = {
        'arithmetic': {'name': 'Arithmetic', 'difficulty': 1},
        'algebra_basics': {'name': 'Algebra Basics', 'difficulty': 2},
        'geometry': {'name': 'Geometry', 'difficulty': 3},
        'algebra_adv': {'name': 'Advanced Algebra', 'difficulty': 4},
        'trigonometry': {'name': 'Trigonometry', 'difficulty': 5},
        'calculus': {'name': 'Calculus', 'difficulty': 6}
    }

   
    prerequisites = [
        ('arithmetic', 'algebra_basics'),
        ('algebra_basics', 'geometry'),
        ('algebra_basics', 'algebra_adv'),
        ('geometry', 'trigonometry'),
        ('algebra_adv', 'trigonometry'),
        ('trigonometry', 'calculus')
    ]

   
    ai = LearningPathAI(topics, prerequisites)
    
   
    print("Displaying the knowledge graph... (Close the plot window to continue)")
    ai.visualize_graph()

   
    student_mastered_topics = set()
    print("\n--- Starting Learning Simulation ---")

    while True:
        recommendation = ai.get_recommendation(student_mastered_topics)

        if recommendation is None:
            print("\nCongratulations! You have mastered all topics.")
            break

        recommended_topic_name = topics[recommendation]['name']
        print(f"\nAI Recommendation: You should learn '{recommended_topic_name}' next.")
        
        
        while True:
            action = input(f"Type 'done' when you have mastered '{recommended_topic_name}', or 'quit' to exit: ").lower()
            if action == 'done':
                student_mastered_topics.add(recommendation)
                print(f"Great! Added '{recommended_topic_name}' to your mastered skills.")
                print(f"Your mastered topics: {[topics[t]['name'] for t in student_mastered_topics]}")
                break
            elif action == 'quit':
                print("Exiting simulation.")
                return
            else:
                print("Invalid input. Please type 'done' or 'quit'.")

if __name__ == "__main__":
    simulate_learning()
