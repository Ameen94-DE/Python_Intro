#Find the top N most frequent words in a text file using PySpark
from pyspark.sql import SparkSession
from pyspark.sql.functions import explode, split, col, lower, regexp_replace, desc

spark=SparkSession.builder.appName("Top N Most Frequent Words").getOrCreate()

# Load the text file into a DataFrame
file_path="path/to/your/textfile.txt"
text_df=spark.read.text(file_path)

words_df=text_df.select(explode(split(lower(regexp_replace(col("value"), "[^a-zA-Z0-9\\s]", "")), "\\s+")).alias("word"))

# Filter out empty strings
words_df=words_df.filter(col("word") != "")

# Count the frequency of each word
word_count_df=words_df.groupBy("word").count()

# Get the top N most frequent words
N=10
top_n_words_df=word_count_df.orderBy(desc("count")).limit(N)
top_n_words_df.show(truncate=False)
