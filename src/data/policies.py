from policy import Policy
from chaos import OppositionLeader


opposition_leaders = [
    OppositionLeader("Max Strongman", "Populist", 9, 4),
    OppositionLeader("Clara Bishop", "Technocrat", 3, 8),
    OppositionLeader("Jack Blaze", "Culture Warrior", 8, 5),
]

policies = [
  Policy("Raise income tax", {"budget": 12, "approval": -4, "inequality": -3}),
  Policy("Cut income tax", {"budget": -12, "approval": 3, "gdp": 4, "inequality": 3}),
  Policy("Corporate tax hike", {"budget": 10, "gdp": -3, "approval": -2, "inequality": -2}),
  Policy("Small business grants", {"budget": -8, "gdp": 4, "approval": 3}),
  Policy("Expand welfare", {"budget": -14, "happiness": 7, "inequality": -6, "approval": 3}),
  Policy("Cut welfare", {"budget": 10, "happiness": -7, "inequality": 6, "approval": -5}),
  Policy("Increase healthcare funding", {"budget": -12, "happiness": 6, "approval": 4}),
  Policy("Privatise hospitals", {"budget": 8, "happiness": -6, "approval": -4}),
  Policy("Fund public schools", {"budget": -10, "happiness": 3, "gdp": 2, "approval": 4}),
  Policy("Cut university fees", {"budget": -9, "happiness": 4, "approval": 3, "inequality": -2}),
  Policy("Reduce education spending", {"budget": 8, "happiness": -4, "gdp": -2, "approval": -4}),
  Policy("Build public housing", {"budget": -15, "happiness": 6, "inequality": -4, "approval": 5}),
  Policy("First-home buyer grants", {"budget": -8, "happiness": 3, "approval": 3}),
  Policy("Loosen zoning laws", {"budget": 0, "gdp": 3, "happiness": 2, "approval": -2}),
  Policy("Rent freeze", {"happiness": 4, "approval": 3, "gdp": -2}),
  Policy("Carbon tax", {"budget": 8, "gdp": -2, "happiness": -1, "approval": -3}),
  Policy("Green energy subsidies", {"budget": -10, "gdp": 3, "happiness": 3, "approval": 4}),
  Policy("Approve new coal mine", {"budget": 6, "gdp": 4, "happiness": -4, "approval": -2}),
  Policy("Increase immigration", {"gdp": 5, "happiness": -2, "approval": -3}),
  Policy("Reduce immigration", {"gdp": -3, "approval": 2, "happiness": 1}),
  Policy("Increase police funding", {"budget": -7, "approval": 3, "happiness": 1}),
  Policy("Civil liberties reform", {"approval": 2, "happiness": 3})
]
