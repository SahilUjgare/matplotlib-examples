import matplotlib.pyplot as plt

# Simple Line Plot

x = [1, 2, 3, 4, 5]
y = [2, 4, 6, 8, 10]
plt.plot(x, y, marker='o', color='blue', linestyle='--')
plt.title("Simple Line Plot")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.grid(True)
plt.show()


# Bar Chart Example

languages = ["Python", "Java", "C++", "JavaScript", "C#"]
popularity = [85, 70, 60, 75, 50]
plt.bar(languages, popularity, color="skyblue")
plt.title("Programming Language Popularity")
plt.xlabel("Languages")
plt.ylabel("Popularity (%)")
plt.show()


# Histogram Example

data = np.random.randn(1000)  # generate random data
plt.hist(data, bins=30, color="purple", edgecolor="black")
plt.title("Histogram Example")
plt.xlabel("Values")
plt.ylabel("Frequency")
plt.show()

# Scatter Plot Example

x = np.random.rand(50)
y = np.random.rand(50)
plt.scatter(x, y, color="red", marker="x")
plt.title("Scatter Plot Example")
plt.xlabel("X values")
plt.ylabel("Y values")
plt.show()

# Pie Chart Example

activities = ["Sleeping", "Working", "Studying", "Exercise", "Others"]
time_spent = [8, 8, 3, 2, 3]
plt.pie(time_spent, labels=activities, autopct="%1.1f%%", startangle=90)
plt.title("Daily Activity Distribution")
plt.show()
