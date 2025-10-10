import matplotlib.pyplot as plt
life_exp = [0.3,0.1,1.4]
plt.hist(life_exp)

# Display histogram
plt.show()


# Build histogram with 5 bins

plt.hist(life_exp,bins=5)

# Show and clean up plot
plt.show()
plt.clf()

# Build histogram with 20 bins
plt.hist(life_exp,bins = 20)



# Show and clean up again
plt.show()
plt.clf()


# Basic scatter plot, log scale
plt.scatter(gdp_cap, life_exp)
plt.xscale('log') 

# Strings
xlab = 'GDP per Capita [in USD]'
ylab = 'Life Expectancy [in years]'
title = 'World Development in 2007'

# Add axis labels
plt.xlabel("GDP per Capita [in USD]")
plt.ylabel("Life Expectancy [in years]")



# Add title
plt.title("World Development in 2007")

# Definition of tick_val and tick_lab
tick_val = [1000, 10000, 100000]
tick_lab = ['1k', '10k', '100k']

# Adapt the ticks on the x-axis
plt.xticks(tick_val,tick_lab)
# After customizing, display the plot
plt.show()

# plt.scatter(x = gdp_cap, y = life_exp, s = np.array(pop) * 2,alpha=0.8,c=col)
