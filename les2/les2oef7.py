"""""Oefening 7
Volgens de chinese dierenriem zijn we dit jaar het jaar van de tijger. Om dit te
berekenen zijn er 12 dieren die in een 12-jarige cyclus telkens de naam geven aan
het jaar. Je vindt bvb hier een overzicht: https://wikikids.nl/Chinese_sterrenbeelden.
Schrijf een programma dat een jaar vraagt aan de gebruiker en teruggeeft welk dier
het jaar bepaalt. Je programma werkt voor elk jaar groter dan of gelijk aan 0.
"""

year = (int(input("Welk jaar ben je geboren? ")))
beginYear = 1924

# volgorde: Rat  | Os  | Tijger  | Konijn  | Draak  | Slang  | Paard  | Geit  | Aap  | Haan  | Hond  | Varken

match year:
    case 1924 | 1936 | 1948 | 1960 | 1972| 1984 | 1996 | 2008 | 2020:
        print("jij bent een Rat in de Chinese dierenriem.")
    case 1925 | 1937 | 1949 | 1961 | 1973 | 1985 | 1997 | 2009 | 2021:
        print ("jij bent een Os in de Chinese dierenriem.")
    case 1926  | 1938  | 1950  | 1962  | 1974  | 1986  | 1998  | 2010  | 2022:
        print ("jij bent een Tijger in de Chinese dierenriem.")
    case 1927  | 1939  | 1951  | 1963  | 1975  | 1987  | 1999  | 2011  | 2023:
        print ("jij bent een Konijn in de Chinese dierenriem.")
    case 1928  | 1940  | 1952  | 1964  | 1976  | 1988  | 2000  | 2012  | 2024:
        print ("jij bent een Draak in de Chinese dierenriem.")
    case 1929  | 1941  | 1953  | 1965  | 1977  | 1989  | 2001  | 2013  | 2025:
        print ("jij bent een Slang in de Chinese dierenriem.")
    case 1930  | 1942  | 1954  | 1966  | 1978  | 1990  | 2002  | 2014  | 2026:
        print ("jij bent een Paard in de Chinese dierenriem.")
    case 1931  | 1943  | 1955  | 1967  | 1979  | 1991  | 2003  | 2015  | 2027:
        print ("jij bent een Geit in de Chinese dierenriem.")
    case 1932  | 1944  | 1956  | 1968  | 1980  | 1992  | 2004  | 2016  | 2028:
        print ("jij bent een Aap in de Chinese dierenriem.")
    case 1933  | 1945  | 1957  | 1969  | 1981  | 1993  | 2005  | 2017  | 2029:
        print ("jij bent een Haan in de Chinese dierenriem.")
    case 1934  | 1946  | 1958  | 1970  | 1982  | 1994  | 2006  | 2018  | 2030:
        print ("jij bent een Hond in de Chinese dierenriem.")
    case 1935  | 1947  | 1959  | 1971  | 1983  | 1995  | 2007  | 2019  | 2031:
        print ("jij bent een Varken in de Chinese dierenriem.")