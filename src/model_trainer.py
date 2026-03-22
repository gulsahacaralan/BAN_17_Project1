import mlflow
import mlflow.sklearn
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error

def train_house_model(data):
    mlflow.set_tracking_uri("http://0.0.0.0:5000")
    with mlflow.start_run(run_name="HousePrice_RF_Model"):
        X = data.drop('SalePrice', axis=1)
        y = data['SalePrice']
        
        n_est = 100
        model = RandomForestRegressor(n_estimators=n_est, random_state=42)
        model.fit(X, y)
        
        mse = mean_squared_error(y, model.predict(X))
        
        mlflow.log_param("n_estimators", n_est)
        mlflow.log_metric("mse", mse)
        mlflow.sklearn.log_model(model, "model")
        
        return model, mse