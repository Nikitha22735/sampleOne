
import json
credentialsjsonFile = "data\credentials.json"
def getJsonValues(file):
    with open(file) as f:
        testData = json.load(f)
        print(testData)
        return testData