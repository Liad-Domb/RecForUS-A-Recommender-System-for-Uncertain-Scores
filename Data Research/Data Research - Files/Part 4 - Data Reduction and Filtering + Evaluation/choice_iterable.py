from typing import List
class Choices:
    """
    Iterable class that generates all ordered combinations of `numChoice` indices 
    from a range of `allSamples`, without replacement and in increasing order.

    This is equivalent to iterating over combinations(range(allSamples), numChoice),
    but implemented manually for efficiency or control.

    Example:
    --------
    >>> for choice in Choices(5, 3):
    ...     print(choice)
    [0, 1, 2]
    [0, 1, 3]
    [0, 1, 4]
    [0, 2, 3]
    ...
    [2, 3, 4]

    Raises:
        ValueError: if allSamples < numChoice
    """
    def __init__(self, allSamples: int = 15, numChoice: int = 5):
        """
        Parameters:
        -----------
        allSamples : int
            Total number of samples to choose from.
        numChoice : int
            Number of items to choose in each combination.
        """
        if allSamples < numChoice:
            raise ValueError("Too many choices out of number of samples")
        self.allSamples = allSamples
        self.numChoice = numChoice
        
        
    def __iter__(self):
        return ChoiceIterator(self.allSamples, self.numChoice)

class ChoiceIterator:
    """
    Iterator class that yields all increasing-order index combinations
    of `numChoice` elements chosen from a set of size `allSamples`.

    Internal state tracks the current combination using a list of indices.
    """
    def __init__(self, allSamples, numChoice):
        """
        Parameters:
        -----------
        allSamples : int
            Total number of elements in the range.
        numChoice : int
            Size of each combination.
        """
        self.allSamples = allSamples
        self.numChoice = numChoice
        self.choiceList = [i for i in range(self.numChoice)]
        self.endOfChoices = False
        
    def __iter__(self):
        return self
        
    def __next__(self):
        """
        Returns:
        --------
        List[int]
            The next combination of indices.

        Raises:
        -------
        StopIteration:
            When all combinations have been generated.
        """
        if self.endOfChoices:
            raise StopIteration
            
        if (self.choiceList[self.numChoice - 1] < self.allSamples - 1):
            returnList = self.choiceList.copy()
            self.choiceList[self.numChoice - 1] += 1
            return returnList
            
        for i in range(self.numChoice - 2, -1, -1):
            if self.choiceList[i] < self.allSamples - (self.numChoice - i):
                advancePoint = i
                advanceValue = self.choiceList[i] + 1
                break
        else:
            self.endOfChoices = True
            return self.choiceList
            
        returnList = self.choiceList.copy()
        for i in range(self.numChoice - advancePoint):
            self.choiceList[advancePoint + i] = advanceValue + i
        return returnList
        
if __name__ == '__main__':
    # Demonstration: print all 3-combinations from a pool of 7 items
    for ls in Choices(7, 3):
        print(ls)
        