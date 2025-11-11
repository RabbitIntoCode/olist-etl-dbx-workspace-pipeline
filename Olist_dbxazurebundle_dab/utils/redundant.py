class reuse:
    def dropColumns(self,df,columns):
        df = df.drop(*columns) #'*' Removes brackets from data and sends only values , This is called unpacking  of list
        return df
    # If we have list and want to convert to a string we can use eval() method
    def dropDups(self,df,columns):
        df = df.dropDuplicates(columns) 
        return df
