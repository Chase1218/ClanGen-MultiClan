class WhiteSpotting:
    def get_white_coverage(self):
        coverage = (self.white_spotting.count("WS") * 2 + self.white_spotting.count("Ws"))
        if coverage == 4:
            return "Full"
        elif coverage == 3:
            return "High"
        elif coverage == 2:
            return "Medium"
        elif coverage == 1:
            return "Low"
        else:
            return "None"