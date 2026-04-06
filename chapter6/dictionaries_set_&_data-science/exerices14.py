from matplotlib import pyplot as plt


def plot_scores(data):
    plt.bar(data.keys(), data.values())
    plt.title('student Scores')
    plt.show()

plot_scores({'Alex':88,'sam':85,'lily':92})

print()
print()

scores ={'Alex':70}
scores['Alex'] =90
plot_scores(scores)