from app.core.config import get_models


class Fallback:

    def __init__(self, mode):

        self.models = get_models(mode)

        if self.models is None:
            raise ValueError("Mode must be 'fast' or 'pro'")

        self.index = 0

    def current_model(self):

        return self.models[self.index]

    def has_next(self):

        return self.index < len(self.models) - 1

    def next_model(self):

        if self.has_next():

            self.index += 1

            return self.models[self.index]

        return None

    def reset(self):

        self.index = 0