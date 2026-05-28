import bentoml
from pydantic import BaseModel

# Create BentoML service
@bentoml.service
class IrisClassifier:

    @bentoml.api
    def predict(self, input_data: dict) -> dict:

        return {
            "prediction": "Iris-setosa"
        }