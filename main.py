from functions import registerUsers, recordMeasurements, averageMeasurements, classifyAverage

users = registerUsers(2)
measures = recordMeasurements(200)
average = averageMeasurements(measures)
classification = classifyAverage(average)
print(classification)