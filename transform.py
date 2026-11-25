import duckdb 



duckdb.read_parquet("bronze_website_session.parquet") 


clean = duckdb.sql("""
    SELECT DISTINCT *,
        SPLIT_PART(browser_os, '|', 1) AS browser_option1,
        SPLIT_PART(browser_os, '|', 2) AS browser_option2,
        COALESCE(session_quality_score, AVG(session_quality_score)over()) as new_session_quality_score

    FROM "bronze_website_session.parquet"

""")

print(clean)


duckdb.sql("""
    COPY (
        SELECT DISTINCT *,
            SPLIT_PART(browser_os, '|', 1) AS browser_option1,
            SPLIT_PART(browser_os, '|', 2) AS browser_option2,
            COALESCE(session_quality_score, AVG(session_quality_score)over()) as new_session_quality_score

    FROM "bronze_website_session.parquet"
    )
    TO 'silver_website_session.parquet'
    (FORMAT PARQUET);
""")


# reading the parquet na file
#read_sessions= duckdb.sql("SELECT * FROM read_parquet('output.parquet')")
#print(read_sessions)

# so a total of 715 ka columns tapos pag distinct nahimo siya og 700 ka rows kay gina remove niya ang duplkicates
#distinct_sessions= duckdb.sql("""
#    SELECT DISTINCT *
#    FROM read_parquet('output.parquet')
#""")
#print(distinct_sessions)

#so gina separate niya ang browser_os since naay duha ka values nga separated by a pipe | so gina split niya into two columns
#splitting_sessions= duckdb.sql("""
#    SELECT
#        SPLIT_PART(browser_os, '|', 1) AS browser_option1,
#        SPLIT_PART(browser_os, '|', 2) AS browser_option2
#    FROM read_sessions
#""")

#print(splitting_sessions)

#naay_NaN_sessions= duckdb.sql("""
#    SELECT 
#        COUNT(*) - session_id AS NaN_count
#    FROM read_sessions 
#""")

# print(naay_NaN_sessions)



# checking if naay missing tas mao ra ako i coalesce
#count=duckdb.sql("SELECT COUNT(*) - COUNT(session_quality_score) AS session_nan_count FROM read_parquet('output.parquet')")
#print(count)

#session_id = 0
#session_id=0
#session_date=0
# customer_id=0
# store_id=0
# device_type=0
# browser_os=0
# session_purchase_made=0
# session_duration_minutes=0
# session_pages_visited=0
# session_quality_score=21

#kaning session_quality_score akong i parquet