import random
import matplotlib.pyplot as plt

class Environment:
    def __init__(self, width, height, initial_food):
        self.width = width
        self.height = height
        self.food = initial_food
        self.grid = [[0 for _ in range(width)] for _ in range(height)]
        self.available_locations = [(x, y) for x in range(width) for y in range(height)]

    def update_food(self):
        # Simulate food growth/decay
        food_change = random.randint(-5, 10)
        self.food = max(0, self.food + food_change)

    def get_food(self):
        return self.food

    def is_valid_location(self, x, y):
        return 0 <= x < self.width and 0 <= y < self.height

    def get_random_location(self):
        if not self.available_locations:
            return None
        return random.choice(self.available_locations)

    def remove_location(self, location):
        if location in self.available_locations:
            self.available_locations.remove(location)

    def add_location(self, location):
        if location not in self.available_locations:
            self.available_locations.append(location)

class Organism:
    def __init__(self, organism_id, environment, initial_energy=100):
        self.id = organism_id
        self.energy = initial_energy
        self.environment = environment
        location = self.environment.get_random_location()
        if location:
            self.x, self.y = location
            self.environment.remove_location(location)
        else:
            self.x, self.y = -1, -1 # Mark as dead if no space
            self.energy = 0

    def move(self):
        if self.energy <= 0:
            return

        possible_moves = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        dx, dy = random.choice(possible_moves)
        new_x, new_y = self.x + dx, self.y + dy

        if self.environment.is_valid_location(new_x, new_y):
            old_location = (self.x, self.y)
            self.x, self.y = new_x, new_y
            self.energy -= 5
            self.environment.add_location(old_location)
            self.environment.remove_location((new_x, new_y))

    def eat(self):
        if self.energy <= 0:
            return

        food_available = self.environment.get_food()
        if food_available > 0:
            eat_amount = min(20, food_available)
            self.energy += eat_amount
            self.environment.food -= eat_amount

    def reproduce(self, organism_id):
        if self.energy >= 200:
            self.energy -= 100
            child = Organism(organism_id, self.environment, initial_energy=50)
            return child
        return None

    def is_alive(self):
        return self.energy > 0

    def get_location(self):
        return (self.x, self.y)

def simulate(environment, organisms, num_steps=100):
    all_organisms = organisms[:]
    organism_id_counter = len(organisms)

    for step in range(num_steps):
        print(f"Step {step}: Food = {environment.get_food()}, Organisms = {len(all_organisms)}")

        # Update environment
        environment.update_food()

        # Organism actions
        new_organisms = []
        for organism in all_organisms[:]: #Iterate over a copy to allow modification
            if not organism.is_alive():
                all_organisms.remove(organism)
                environment.add_location(organism.get_location())
                continue

            organism.move()
            organism.eat()
            child = organism.reproduce(organism_id_counter)
            if child:
                new_organisms.append(child)
                organism_id_counter += 1

        all_organisms.extend(new_organisms)

    return all_organisms

# Simulation setup
width = 20
height = 20
initial_food = 200
environment = Environment(width, height, initial_food)

# Initial organisms
initial_organisms = []
for i in range(5):
    initial_organisms.append(Organism(i, environment))

# Run simulation
final_organisms = simulate(environment, initial_organisms, num_steps=50)

# Print final results
print(f"\nSimulation complete. {len(final_organisms)} organisms remaining.")

# Visualization (optional)
def visualize_simulation(environment, organisms):
    grid = [[0 for _ in range(environment.width)] for _ in range(environment.height)]
    for organism in organisms:
        if organism.is_alive():
            x, y = organism.get_location()
            grid[y][x] = 1  # Mark organism presence

    plt.imshow(grid, cmap='viridis', origin='upper')
    plt.title('Ecosystem Simulation')
    plt.xlabel('X Coordinate')
    plt.ylabel('Y Coordinate')
    plt.colorbar(label='Organism Presence (1=Yes, 0=No)')
    plt.show()

visualize_simulation(environment, final_organisms)