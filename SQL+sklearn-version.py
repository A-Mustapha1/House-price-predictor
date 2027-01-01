import sqlite3
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split

# Connecting to the SQL database
conn = sqlite3.connect("housing.db")
cursor = conn.cursor()

# Using SQL to select features and target as well as filtering out any NULL values
query = """
    SELECT 
        LotArea, 
        YearBuilt, 
        FirstFlrSF, 
        SecondFlrSF, 
        FullBath, 
        BedroomAbvGr, 
        TotRmsAbvGrd, 
        SalePrice
    FROM houses
    WHERE SalePrice IS NOT NULL
      AND LotArea IS NOT NULL
      AND YearBuilt IS NOT NULL;
"""

rows = cursor.execute(query).fetchall()
conn.close()

#separating features and target
X = [list(row[:-1]) for row in rows]  
y = [row[-1] for row in rows]         

# Splitting the data into training and validation data
train_X, val_X, train_y, val_y = train_test_split(X, y, random_state=1)

# defining the model
rf_model = RandomForestRegressor(random_state=1)

# fitting the model with the training data
rf_model.fit(train_X, train_y)

# making validation predictions and calculating mean absolute error
rf_val_predictions = rf_model.predict(val_X)
rf_val_mae = mean_absolute_error(rf_val_predictions, val_y)

# printing the mean absolute error for the SQL + Random Forest Model
print("Validation MAE for SQL + Random Forest Model: {:,.0f}".format(rf_val_mae))

# run the model on a sample house
# Order: [LotArea, YearBuilt, FirstFlrSF, SecondFlrSF, FullBath, BedroomAbvGr, TotRmsAbvGrd]
sample_house = [[8500, 2005, 1200, 800, 2, 3, 7]]
predicted_price = rf_model.predict(sample_house)[0]
print(f"Estimated Price for Sample House: ${predicted_price:,.0f}")