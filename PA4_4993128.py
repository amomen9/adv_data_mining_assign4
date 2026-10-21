import pysubdisc
import pandas
import matplotlib.pyplot as plt


# Load the Adult data
data = pandas.read_csv('adult.txt')

# Examine input data
table = pysubdisc.loadDataFrame(data)
print(table.describeColumns())



print('\n\n******* Section 1 *******\n')

# SECTION 1
# Set up SD with default settings, based on a 'single nominal' setting
sd = pysubdisc.singleNominalTarget(data, 'target', 'gr50K')

# Print the default settings
print(sd.describeSearchParameters())

# Do the actual run
sd.run()

# Print the subgroups
print(sd.asDataFrame())


print('\n\n******* Section 2 *******\n')

# SECTION 2
sd = pysubdisc.singleNominalTarget(data, 'target', 'gr50K')
sd.qualityMeasure = 'CORTANA_QUALITY'
sd.qualityMeasureMinimum = 0.1

# BEGIN IMPLEMENTATION
sd.searchDepth = 1	# single-constraint subgroups
sd.numericStrategy = 'NUMERIC_BEST'	# 'bins' -> 'best'

# END IMPLEMENTATION

sd.run(verbose=False)

print(sd.asDataFrame())


print('\n\n******* Section 3 *******\n')

# SECTION 3
sd = pysubdisc.singleNominalTarget(data, 'target', 'gr50K')
sd.qualityMeasure = 'CORTANA_QUALITY'

# BEGIN IMPLEMENTATION
sd.numericStrategy= 'NUMERIC_BEST'	# like section 2
sd.searchDepth = 2	# subgroups of 1 or 2 constraints
sd.qualityMeasureMinimum = 0.25	# raise the bar, 25% of max quality for Cortana
# END IMPLEMENTATION

sd.run(verbose=False)

print(sd.asDataFrame())



print('\n\n******* Section 4 *******\n')

# SECTION 4
sd_no_filter = pysubdisc.singleNominalTarget(data, 'target', 'gr50K')
sd_no_filter.qualityMeasure = 'CORTANA_QUALITY'

# BEGIN IMPLEMENTATION
sd_no_filter.numericStrategy= 'NUMERIC_BEST'
sd_no_filter.searchDepth = 2
sd_no_filter.qualityMeasureMinimum =0.25
sd_no_filter.filterSubgroups = False	# turn off generalization-aware filtering
# END IMPLEMENTATION

sd_no_filter.run(verbose=False)

print(sd_no_filter.asDataFrame())

print("Subgroup count with filtering turned ON: ", len(sd.asDataFrame()))	# reusing the result from Section 3 here
print("Subgroup count with filtering turned OFF: ", len(sd_no_filter.asDataFrame()))

# Compute pattern team of size 3 from the found subgroups

# BEGIN IMPLEMENTATION
patternTeam, grouping = sd_no_filter.getPatternTeam(3,returnGrouping=True, verbose=False)
print("\nPattern team (size of 3):")
print(patternTeam)
print("\nGrouping of the subgroups with respect to the pattern team:")
print(grouping)
# END IMPLEMENTATION

print('\n\n******* Section 5 *******\n')

# SECTION 5
sd = pysubdisc.singleNominalTarget(data, 'target', 'gr50K')

# BEGIN IMPLEMENTATION
sd.numericStrategy= 'NUMERIC_BEST'
sd.searchDepth = 2
sd.filterSubgroups = True #Swithing filtering on again
sd.qualityMeasure = 'RELATIVE_LIFT'
sd.qualityMeasureMinimum = 0
# END IMPLEMENTATION

sd.run(verbose=False)

print(sd.asDataFrame())



print('\n\n******* Section 6 *******\n')

# SECTION 6

# BEGIN IMPLEMENTATION
# Find significant subgroups
sd.minimumCoverage= 5
sd.qualityMeasureMinimum = 3 # This value works with Relative Lift
# END IMPLEMENTATION

sd.run(verbose=False)

print(sd.asDataFrame())



print('\n\n******* Section 7 *******\n')

# SECTION 7
# BEGIN IMPLEMENTATION
sd = pysubdisc.singleNumericTarget(data,'age')
sd.numericStrategy = 'NUMERIC_BEST'
sd.searchDepth = 2
sd.qualityMeasureMinimum= 0
sd.minimumCoverage = 100 # 10% of the data length 1000
# END IMPLEMENTATION

sd.run(verbose=False)

print("Average age in the data: ", data['age'].mean())
print(sd.asDataFrame())



print('\n\n******* Section 8 *******\n')

# SECTION 8
# run 100 swap-randomised SD runs in order to determine the minimum required quality to reach a significance level alpha = 0.05

# BEGIN IMPLEMENTATION
# Dynamically generate the 0.05 p-value value of appropriate quality measure to keep only significant subgroups
sd.computeThreshold(significanceLevel=0.05,method='SWAP_RANDOMIZATION',amount=100,setAsMinimum=True)
# END IMPLEMENTATION

sd.run(verbose=False)

print("Minimum quality for significance: ", sd.qualityMeasureMinimum)
print(sd.asDataFrame())

