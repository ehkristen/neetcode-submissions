class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        columns_map = {0: [], 1: [], 2: [],
        3: [], 4: [], 5: [], 6: [], 7: [], 
        8: []}
        sq_map = {0: [], 1: [], 2: [],
        3: [], 4: [], 5: [], 6: [], 7: [], 
        8: []}
        row_count = 0

        for row in board:
            cleaned_row = [x for x in row if x != "."]
            has_dups = len(cleaned_row) != len(set(cleaned_row))
            if (has_dups):
                return False
            columns_map[0].append(row[0])
            columns_map[1].append(row[1])
            columns_map[2].append(row[2])
            columns_map[3].append(row[3])
            columns_map[4].append(row[4])
            columns_map[5].append(row[5])
            columns_map[6].append(row[6])
            columns_map[7].append(row[7])
            columns_map[8].append(row[8])

            temp = ((row_count//3)*3)
            print(temp)
            print(row_count)

            sq_map[(temp)].extend(
                [row[0], row[1], row[2]])
            sq_map[(temp +(1))].extend(
                [row[3], row[4], row[5]])
            sq_map[(temp +(2))].extend(
                [row[6], row[7], row[8]])

            row_count += 1

        for col in columns_map.values():
            cleaned_col = [x for x in col if x != "."]
            has_dups = len(cleaned_col) != len(set(cleaned_col))
            if (has_dups):
                return False
        
        for sq in sq_map.values():
            cleaned_sq  = [x for x in sq if x != "."]
            has_dups = len(cleaned_sq) != len(set(cleaned_sq))
            if (has_dups):
                return False
        return True


