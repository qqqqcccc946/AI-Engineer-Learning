from dataclasses import dataclass
from .service import ModelRecord


@dataclass
class ScoreFilter:
    min_score:int|float
    def matches(self,model:ModelRecord) -> bool:
        return self.min_score <= model["score"]

if __name__ == "__main__":
    model = {"name": "GPT", "score": 95}

    filter1 = ScoreFilter(90)
    filter2 = ScoreFilter(98)

    print(filter1.matches(model))
    print(filter2.matches(model))
