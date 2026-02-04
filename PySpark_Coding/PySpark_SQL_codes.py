#1. Second Highest Salary for an employee

from pyspark.sql.window import Window
from pyspark.sql.functions import col, lit, dense_rank, rank
import pyspark.sql.functions as F 

#Method 1: With Windows functions
window_spec=Window.orderBy(F.col("salary").desc())
df_rnk=df.withColumn("rank", F.dense_rank().over(window_spec))
df_final=df_rank.filter(F.col("rank")==2).show()

#Method 2: With subquery
df_1=df.select(F.col("salary").distinct().orderBy(F.col("salary").desc()).limit(2))
df_1.collect()[1][0] #  2nd row, 1st column

#Method 3: By using Spark.sql
df_1=df.createOrReplaceTempView("employee")
df_2=spark.sql("select * from employee").show()
df_3=spark.sql("""select max(salary) as second_highest_salary from employee where salary < (select max(salary) from employee)""").show()

#Method 4: By using Spark.sql with windows functions
df_1=spark.sql("""select salary from employee ( select id, name, salary, dense_rank() over (order by salary desc)as rnk from employee)t where rnk=2
""").show()

################################################################
#2. Find the Duplicate records in a table

