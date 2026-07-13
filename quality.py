import pandas as pd


def calcular_qualidade(df):
    
    total_cells = df.size
    total_empty = df.isna().sum().sum()
    total_dup = df.duplicated().sum()
    total_problems = total_dup + total_empty
    
    score = 100 - ((total_problems / total_cells) * 100) 
    
    
    issues = []
    
    pct_empty = ( total_empty/ total_cells) * 100
    pct_dup = (total_dup / total_cells) * 100
    
    
    if total_empty > 0:
        issues.append(f'{pct_empty:.2f}% of cells are empty')
        
    if total_dup > 0 :
        issues.append(f'{pct_dup:.2f}% of rows are duplicated')
        
    return {"score": score,
            "issues": issues,
            "pct_empty": pct_empty,
            "pct_dup": pct_dup}