from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler

def get_preprocessor(numerical_cols, categorical_cols):
 
   
    
    numerical_transformer = StandardScaler()
    
   
    # handle_unknown='ignore' - if unseen category appears during transform, ignore it
    categorical_transformer = OneHotEncoder(handle_unknown='ignore', sparse_output=False)
    
    preprocessor = ColumnTransformer(
        transformers=[
            ('num', numerical_transformer, numerical_cols),
            ('cat', categorical_transformer, categorical_cols)
        ],
        remainder='drop' # if any columns are not specified, drop them
    )
    
    return preprocessor