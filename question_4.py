import random

class GameTile:
    def __init__(self, features: list[str]) -> None:
        self._features = features
        self._coordinates = []
        self._orientation = 0

    def __str__(self) -> str:
        if self._coordinates:
            coords_str = ":".join(map(str, self._coordinates))
        else:
            coords_str = "None"
            
        features_str = ",".join(map(str, self._features))
        return f"<{features_str},{coords_str},{self._orientation}>"
    
    def rotate(self, direction) -> None:
        if direction:
            if self._orientation == 3:
                self._orientation = 0
            else:
                self._orientation += 1
        else:
            if self._orientation == 0:
                self._orientation = 3
            else:
                self._orientation -= 1

    def rotated_features(self) -> list[str]:
        o = self._orientation % 4
        if o == 0:
            return self._features[:]
        return self._features[-o:] + self._features[:-o]

    @property
    def features(self):
        return self._features
    
    @property
    def orientation(self):
        return self._orientation
    
    @property
    def coordinates(self):
        return self._coordinates
    
    @coordinates.setter
    def coordinates(self, new_coordinates: list[int]):
        if len(new_coordinates) != 2:
            raise ValueError("The list of coordinates must contain exactly two values.")
        
        if not all(type(c) == int for c in new_coordinates):
            raise TypeError("Coordinates in the list must be integers.")
        
        self._coordinates = new_coordinates


class BagOfTiles:
    def __init__(self) -> None:
        self._bag = []

    def generate(self) -> None:
        FEATURES = ['C', 'R', 'F']
        
        for f in FEATURES:
            for _ in range(2):
                self._bag.append(GameTile([f, f, f, f]))
        
        for i in range(len(FEATURES)):
            for j in range(i + 1, len(FEATURES)):
                f1 = FEATURES[i]
                f2 = FEATURES[j]
                for _ in range(2):
                    self._bag.append(GameTile([f1, f2, f1, f2]))

        for i in range(len(FEATURES)):
            for j in range(i + 1, len(FEATURES)):
                f1 = FEATURES[i]
                f2 = FEATURES[j]
                for _ in range(2):
                    self._bag.append(GameTile([f1, f1, f2, f2]))

    def draw(self):
        tile = random.choice(self._bag)
        self._bag.remove(tile)
        tile._orientation = random.randint(0, 3)
        return tile
    
    def is_empty(self):
        return len(self._bag) == 0

    @property
    def bag(self):
        return self._bag

class GameBoard:
    def __init__(self, tile):
        self._board = []
        self._available_spaces = []

        tile.coordinates = [0, 0]
        self._board.append(tile)
        self._update_spaces(tile)

    def _update_spaces(self, tile):
        x, y = tile.coordinates
        neighbours = [
            [x, y + 1],
            [x + 1, y],
            [x, y - 1],
            [x - 1, y]
        ]

        if tile.coordinates in self._available_spaces:
            self._available_spaces.remove(tile.coordinates)

        occupied_coords = [t.coordinates for t in self._board]
        for space in neighbours:
            if space not in occupied_coords and space not in self._available_spaces:
                self._available_spaces.append(space)

    def _tile_at(self, coords):
        for tile in self._board:
            if tile.coordinates == coords:
                return tile
        return None

    def _matches(self, tile, coords, orientation):
        x, y = coords
        checks = [
            ([x, y + 1], 2, 0),
            ([x + 1, y], 3, 1),
            ([x, y - 1], 0, 2),
            ([x - 1, y], 1, 3)
        ]

        # Temporarily set orientation to check matches
        original_orientation = tile._orientation
        tile._orientation = orientation
        tile_feats = tile.rotated_features()
        tile._orientation = original_orientation

        for pos, neigh_side, tile_side in checks:
            neighbour = self._tile_at(pos)
            if neighbour:
                neighbour_feats = neighbour.rotated_features()
                if neighbour_feats[neigh_side] != tile_feats[tile_side]:
                    return False
        return True

    def possible_moves(self, tile):
        moves = []
        original_orientation = tile.orientation

        for space in self._available_spaces:
            valid_orientations = []

            for orientation in range(4):
                if self._matches(tile, space, orientation):
                    valid_orientations.append(orientation)

            if valid_orientations:
                moves.append(space + valid_orientations)

        return moves

    def place(self, tile, coords, orientation):
        coords = list(coords)

        if coords not in self._available_spaces:
            raise ValueError("Invalid placement coordinates")

        tile._orientation = orientation
        tile.coordinates = coords
        self._board.append(tile)
        self._update_spaces(tile)