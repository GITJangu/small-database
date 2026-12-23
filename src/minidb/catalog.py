from logging import root
from sqlglot import exp
from sqlglot.optimizer.optimizer import DialectType
from sqlglot.optimizer import optimize
from sqlglot.optimizer.annotate_types import annotate_types
from sqlglot.optimizer.qualify import qualify
from sqlglot.optimizer.normalize import normalize
from sqlglot.optimizer.pushdown_predicates import pushdown_predicates
import sqlglot
from sqlglot import parse_one



class catalog_schema():

    def __init__(self):
        optimizer_catalog = {"catalog_test1": {"new_col1": "TEXT"},
                             "catalog_test2": {"new_col2": "TEXT", "new_col3": "TEXT", "new_col1": "TEXT"}
                             }
        sql_raw = "select * from catalog_test1 JOIN catalog_test2 ON catalog_test1.new_col1 = catalog_test2.new_col2 WHERE new_col1 is not null and new_col1 != 0 ORDER BY new_col1"
        self.tree = sqlglot.parse_one("select * from catalog_test1 JOIN catalog_test2 ON catalog_test1.new_col1 = catalog_test2.new_col2 WHERE new_col1 is not null and new_col1 != 0 ORDER BY new_col1", dialect="postgres")

    def table_names(self):
         self.optimizer_catalog = {"catalog_test1": {"new_col1": "TEXT"},
                             "catalog_test2": {"new_col2": "TEXT", "new_col3": "TEXT", "new_col1": "TEXT"}
                             }
         return self.optimizer_catalog
    def rules(self):
        qualified = qualify(tree, schema=optimizer_catalog, dialect="postgres")

        annotated_tree = annotate_types(tree, schema = optimizer_catalog, dialect="postgres")
        annotated_tree.expressions[0].type.this
        print(annotated_tree.expressions[0].type.this)

        pushdown_tree =pushdown_predicates(tree, dialect="postgres").__init__(sql_raw)

        self.normalized_tree = normalize(tree, dnf=True).__init__(sql_raw)

    def optimize_tree(self):
        self.optimized_tree = optimize(__init__(tree), 
                                  __init__(optimizer_catalog) ,
                                  dialect="postgres",
                                  rules=[rules(qualified), rules(annotated_tree), rules(pushdown_tree), rules(normalized_tree)]
                                  )

   
    #def add_table(self, table_name: exp.Table | str, dialect: DialectType = postgres) -> None:
    #    pass

    #def column_names(self, table: exp.Table | str, dialect: DialectType = postgres, ) -> Sequence[str]:
    #    pass

    #def get_column_type(self, table: exp.Table | str, column: exp.Column | str, dialect: DialectType = postgres,) -> exp.DataType:
    #    pass

def test1():
        optimizer_catalog = {"catalog_test1": {"new_col1": "TEXT"}}
        tree = sqlglot.parse_one("select * from catalog_test1 JOIN catalog_test2 ON catalog_test1.new_col1 = catalog_test2.new_col2 WHERE new_col1 is not null and new_col1 != 0 ORDER BY new_col1", dialect="postgres")

        print(repr(tree))
        print(tree.sql(pretty=True))

        optimized_tree = optimize(tree, optimizer_catalog ,dialect="postgres")
        print(repr(optimized_tree))
        print(optimized_tree.sql(pretty=True))

if __name__ == "__main__":
        catalog_schema(),  test1()

class operators():

    def __init__(self, catalog_schema):
        self.catalog_schema = catalog_schema
        

    def From(self):
        self.op_From = self.catalog_schema.tree.find(exp.From)
        print("self.op_From", self.op_From)
        return self.op_From
    
    def filter(self):
        self.op_filter = self.catalog_schema.tree.find(exp.Where)
        print("self.op_filter", self.op_filter)
        return self.op_filter
    
    def project(self):
        self.op_select = self.catalog_schema.tree.find(exp.Select)
        print("self.op_select", self.op_select)
        return self.op_select

    def join(self):
        self.op_join = self.catalog_schema.tree.find(exp.Join)
        return self.op_join

    def aggregate(self):
        self.op_aggregate = self.catalog_schema.tree.find(exp.And)
        return self.op_aggregate
    
    def sort(self):
        self.op_orderby = self.catalog_schema.tree.find(exp.Order)
        return self.op_orderby
    
    def limit(self):
        self.op_limit = self.catalog_schema.tree.find(exp.Limit)
        return self.op_limit

    def distinct(self):
        self.op_distinct = self.catalog_schema.tree.find(exp.Distinct)
        return self.op_distinct

schema = catalog_schema()
ops = operators(schema)

class planner():
     def __init__(self, data):
        self.data = data
        self.children = []
        print("planner data", self.data)

        node_labels = {
            exp.From: "From",
            exp.Select : "Select",
            exp.Where: "Where",
            exp.Join: "Join",
            exp.And: "And",
            exp.Order: "Order",
            exp.Limit: "Limit",
            exp.Distinct: "Distinct"
        }

def node_tree():

    node_labels = {
                exp.From: "From",
                exp.Select : "Select",
                exp.Where: "Where",
                exp.Join: "Join",
                exp.And: "And",
                exp.Order: "Order",
                exp.Limit: "Limit",
                exp.Distinct: "Distinct"
            }

    arr = []
    root = None
    node_b = None
    node_c = None
    node_d = None
    node_e = None
    node_f = None
    for nodes in ops.catalog_schema.tree.walk():
        label = node_labels.get(type(nodes))
        if label is not None:
            print("label", label, "nodes", nodes)
            arr.append(label)
        print(arr, "nooooooode")


    if any(i == "From" for i in arr):
            root = planner(ops.From())

    
    if any(x == "Select" for x in arr):
            node_b = planner(ops.project())

    
    if any(y == "Join" for y in arr):
            node_c = planner(ops.join())

   
    if any(z == "Where" for z in arr):
        if node_c is not None:
            node_d = planner(ops.filter())
        else:
            node_c = planner(ops.filter())


    if any(a == "And" for a in arr):
        if node_d is not None:
            node_e = planner(ops.aggregate())
        else:
            node_d = planner(ops.aggregate())


    if any(b == "Order" for b in arr):
        if node_c is None:
            node_c = planner(ops.sort())
        elif node_d is None:
            node_d = planner(ops.sort())
        elif node_e is None:
            node_e = planner(ops.sort())
        else:
            node_f = planner(ops.sort())



    root.children.append(node_b)
    root.children.append(node_c)
    node_b.children.append(node_d)
    node_b.children.append(node_e)
    node_e.children.append(node_f)

    print("root", root.data)

    for child in root.children:
        print("child", child.data)

    for child2 in node_b.children:
        print("child2", child2.data)

node_tree()

def physical_plan():
         table = ops.catalog_schema.tree.find(exp.From).this.name
         table2 = ops.catalog_schema.tree.find(exp.Join).this.name
         print(table, table2, "table and table2")

physical_plan()

def nested_loop_join():
    table = ops.catalog_schema.tree.find(exp.From).this.name
    table2 = ops.catalog_schema.tree.find(exp.Join).this.name
    start_up_cost = 0

    for node in ops.catalog_schema.tree.find_all(exp.Column): #Knows to pick the right column to join based on the SQL text, may need to change if the arrangement changes in the future
            if node.table == table2:
                 join_column = node.this.name
    print(join_column, "join_column")
   
    k = schema.table_names()
    print(k, "k")


    print(k[table2], "k[table2]")
    
    if join_column in k[table2]:
            print(join_column, "join_column in k[table2].items()")
            print(k[table2].items(), "k[table2].items() yy")



nested_loop_join()

def dummy_values():

     table = ops.catalog_schema.tree.find(exp.From).this.name
     table2 = ops.catalog_schema.tree.find(exp.Join).this.name
     column1 = ops.catalog_schema.tree.find(exp.Column).this.name


     for node in ops.catalog_schema.tree.find_all(exp.Column): #Knows to pick the right column to join based on the SQL text, may need to change if the arrangement changes in the future
                if node.table == table2:
                     join_column = node.this.name
    
     
     column2 = join_column
     print(column1, column2, "column1 and column2")
     print(table, table2, "table and table2")
     hash_value_pair = {}
     hash_value_no_pair = {}

     #kept table to be column oriented. One row is aposition i in every columns lists. Similar to Duck DB, revisit when we determine build order storage layer, heap files of page, and row orientation.

     hash_value = {"catalog_test1": {"new_col1": ["couch", "vase", "lamp"], "new_col2": ["paper", "pen", "pencil"]}}
     hash_value2 = {"catalog_test2": {"new_col1": ["House", "tower", "skyscraper"], "new_col2": ["couch", "vase", "lamp"], "new_col3": ["blanket", "pillow", "sheet"]}}

    

     #with dummy values need to compair pairs/values to see if they match, if they do create to pair or append that into hash_value_pair
     print(hash_value[table][column1], "hash_value[table][column1]")

     #Tables need records/rows > 1 or iteration will be of characters.
     for x, check in enumerate(hash_value[table][column1]):
        for y, check2 in enumerate(hash_value2[table2][column2]):
            print(check,check2 ,"check")
            if check == check2:
                 hash_value_pair[check, check2] = x
                 print(x, y, hash_value_pair, "hash_value_pair")
            else:
                 hash_value_no_pair[check, check2] = y
                 #print(hash_value_no_pair, "hash_value_no_pair")


     p = list(hash_value[table].keys())
     o = list(hash_value2[table2].keys())
     print(p, o, "po")
     
     record = {}
     for g, j in hash_value_pair.items():
          for l in p:
                record[hash_value[table][l][j], l] = table
          for k in o:
                record[hash_value2[table2][k][j], k] = table2
          print(record, 'record2')

     count = 0
     count_arr = []
     pages = 8 # 8kb bc of postgres

     #column width table 1

     for jl, k in enumerate(p):
        for cwt in hash_value[table][k]:
            for chars in list(cwt):
                    count += 1
            count_arr.append(count)
     print(count_arr)
     print(max(range(len(count_arr))) + 1)

     max_i = 0
     i = count_arr[0]
     for i in count_arr:
          if i > max_i:
               max_i = i
          else:
               continue
     print(max_i)

     kol = max_i / (max(range(len(count_arr))) + 1)
     print(kol)

     column_width_table1 = kol

     #column_width_table2

     count2 = 0
     count_arr2 = []
     for jl2, k2 in enumerate(o):
        for cwt2 in hash_value2[table2][k2]:
            for chars2 in list(cwt2):
                    count2 += 1
            count_arr2.append(count2)
     print(count_arr2)
     print(max(range(len(count_arr2))) + 1)
     
     max_i2 = 0
     i2 = count_arr2[0]
     for i2 in count_arr2:
        if i2 > max_i2:
            max_i2 = i2
        else:
            continue
     print(max_i2)

     kol2 = max_i2 / (max(range(len(count_arr2))) + 1)
     print(kol2)

     total_tuples_table1 = len(hash_value["new_col1"]) + len(hash_value["new_col2"])
     total_tuples_table2 = len(hash_value2["new_col1"]) + len(hash_value2["new_col2"]) + len(hash_value["new_col3"])
     pages = 8 # 8kb bc of postgres
     column_width_table1 = max_i
     column_width_table2 = max_i2
     per_row_header = 24
     tuple_size_table1 = column_width_table1 + per_row_header
     tuple_size_table2 = column_width_table2 + per_row_header
     tuples_per_page1 = pages / tuple_size_table1
     tuples_per_page2 = pages / tuple_size_table2
     total_tuples_in_table1 = pages * total_tuples_in_table1
     total_tuples_in_table2 = pages * total_tuples_in_table2
     total_pages_in_table1 = total_tuples_table1 / tuples_per_page1
     total_pages_in_table2 = total_tuples_table2 / tuples_per_page2


     """""
    tuple_size # sum of column widths + a per row header
                        #postgres has fixed width columns In Postgres, for example, integer is 4 bytes, bigint 8, boolean 1, date 4, and double precision 8.
                        #Planners use an average width taken from data in terms of bytes. x + 1 for anything up to 126 bytes
                        #The row header is per-row bookkeeping the storage layer adds: visibility info, a null bitmap, and alignment padding. In Postgres it's a 23/24 bytes
    
            tuples_per_page # page size / tuple size
            pages_per_table = number of tuples / tuples per page, Note pages are usually 4 - 8 kb
            """
 
    #Idea for how to distinctly call each record with the same values is that we group them by table.
    #so creating a dict within the dict grouping each record by table.


    #Merge Join

    # we need 2 seperate positions stored in a dict. This is to accoutn for column 1 values and column 2 values.

     merge_pairs = {}
     merge_no_pairs = {}
     for f, t in enumerate(hash_value[table][column1]):
          for y, u in enumerate(hash_value2[table2][column2]):
               if f == y:
                    merge_pairs[t, u] = [f, table], [y, table2]
               else: 
                    merge_no_pairs[t, u] = [f, table], [y, table2]

     print(merge_pairs)


     #create the merge hash where records are going to be identified for their table based on mergeed_pairs and columns are sorted for merge join.
     merge = {}
     sorted_column1 = sorted(hash_value[table][column1])
     sorted_column2 = sorted(hash_value2[table2][column2])

     #this allows for elements to identify values and keys. Mainly for merged pairs pair and position
     for pair,position_pair in merge_pairs.items():
        #print(pair, position_pair)
        # create a double loop, one that iterates through the listable columns because to pull every record in the position of the same index to identify an entire row we need to iterate through every column.
        for sc in p:
             #This loop identifies the index and the table in the position pair, this is needed for the elements indexed position.
             for ml, lp in position_pair:
                    #print(ml, 'ml', lp, 'lp')
                    if lp == table:
                        #print(position_pair[ml])
                        #adds the hashvalue that matches the associated table with the proper index and column with table as a unique identifier.
                        merge[hash_value[table][sc][ml], sc] = table
        for oo in o:
             for mo, lo in position_pair:
                  if lp == table2:
                        merge[hash_value2[table2][oo][mo], oo] = table2
     #####print(merge)



def hash_join():
    table = ops.catalog_schema.tree.find(exp.From).this.name
    table2 = ops.catalog_schema.tree.find(exp.Join).this.name
    column1 = ops.catalog_schema.tree.find(exp.Column).this.name
    
    
    for node in ops.catalog_schema.tree.find_all(exp.Column): #Knows to pick the right column to join based on the SQL text, may need to change if the arrangement changes in the future
            if node.table == table2:
                    join_column = node.this.name
        
         
    column2 = join_column
    hash_value_pair = {}
    hash_value_no_pair = {}

    #kept table to be column oriented. One row is aposition i in every columns lists. Similar to Duck DB, revisit when we determine build order storage layer, heap files of page, and row orientation.

    hash_value = {"catalog_test1": {"new_col1": ["couch", "vase", "lamp"], "new_col2": ["paper", "pen", "pencil"]}}
    hash_value2 = {"catalog_test2": {"new_col1": ["House", "tower", "skyscraper"], "new_col2": ["couch", "vase", "lamp"], "new_col3": ["blanket", "pillow", "sheet"]}}

    #Calculate 2 ^ n for how many buckets you want
    #Slot numbers are creted based on 2^n and computed everytime you need it.
    #Slot numbers are computed on the inner and outer table based on a built in function that takes a value into a bigger integer
        #and squeezes integer into the range 0 to n_slots - 1.
    n = int
    n = 3
    execChooseHashTableSize = 2**n
    n = 3

    #print(execChooseHashTableSize, "execChooseHashTableSize")

    #print(hash_value2[table2].keys(), "hash_value2[table2]")
    hash_slot = {}
    o = list(hash_value2[table2].keys())
    #Build phase - all tuples of inner table inserted into hash table
    for l, m in (hash_value2[table2].items()):
        for x, y in enumerate(o):
                #Need to figure out how do we iterate through every element of the inner table to prorperly assume the hash value
                
            #loops iterate through each column takes the value and computes hash value, store col, record with hash value as key
            for i in hash_value2[table2][y]:
                #print(i, "i")
                hash_num2 = hash(i) % execChooseHashTableSize
                hash_slot[i, table2] = hash_num2
                #print(hash_slot, "hash_slot")

        #duplicates are okay to hold in buckets and hash slots, just need a way to identify them and their position when compared to other values



    #Proble phase ast - outter table tupes are compared to hash slots and joined if the join condition is satisfied.
    merge_hash = {}
    hash_slot2 = {}
    p = list(hash_value[table].keys())
    for z, w in (hash_value[table].items()):
         for u, t in enumerate(p):
              for r in hash_value[table][t]:
                   hash_num = hash(r) % execChooseHashTableSize
                   for k, v in hash_slot.items():
                        if hash_num == v and k[0] == r:
                            hash_slot2[r, table] = hash_num
                            #print(hash_slot2, "hash_slot2")
                             
    for p, o in hash_slot2.items():
         for kz, vz in hash_slot.items():
              if o == vz and p[0] == kz[0]:
                   merge_hash[p, o] = kz, vz
                   print(merge_hash, "merge_hash")
    
    


dummy_values()
hash_join()


"""""
def computation_cost(self):
        pass

        #planner Cost Constants, all defaults
        seq_page_cost = 1

        #raising random_page_cost make index scans more expensive, lowering makes index scans cheaper. Raise or lower both values together to change important of disk I/O relative to CPU costs.
        random_page_cost = 4 # non-sequentially-fetched disk page.

        #NOT sensible to set random_page_cost to a value less than seq_page_cost, 

        #set planner's estimate of the cost of processing each row during a query
        cpu_tuple_cost = 0.01 # cost of processing each row of a query

        #set planners estimate of the cost of processing each index during an index scan.
        cpu_index_tuple_cost = 0.005 # cost of processing each index entry during an index scan

        #Set planners estimate cost of processing each operator or function call during a query.
        cpu_operator_cost = 0.0025 # cost of processing each operator or function call

        #Set the planners estimate of the cost of launching parallel worker process
        parallel_setup_cost = 1000 # cost of launching parallel worker process

        #sets the planners estimate of the cost of transferring one tuple from a parallel worker process to another process
        parallel_tuple_cost = 0.1 # cost of transferring one tuple from a parallel worker process to another process

        #Sets the minimum number of table data that must be scanned in order for parallel scan to be considered. Amount of table data scanned is always equal to the size of the table. When indexs are used, amount of table data scanned will normally be less.
        min_parallel_table_scan_size = 8

        #sets the minimum number of index data that must be scanned in order for a parallel scan to be considered. Parallel index scan won't touch the entire table only the amount of pages the planner believes will be touched.
        min_parallel_index_scan_size = 512

        #Sets the planners assumptions about effective size of the disk cache that is available to a single query. This is factored into estimates of the cost of using an index, higher value makes it more likely index scan will be used
        #lower value will make it more likely sequential scans will be used. 
        effective_cache_size = 4 

        #sets minimum average group size required to consider applying eager aggregation.
        min_eager_agg_group_size = 8

        #General Equations

        #Read R once, then do one index lookup into S for each R tuple, A lookup costs about 1.2 I/Os with a hash index or 2-4 with a B+ tree, plus fetching the matching typles
        nested_cost = M +(p_R * M) * lookup_cost

        #Sorting costs about 2 * pages * passess. With two passes each, the total is about 5(M+N).
        sort_merge = sort(R) + sort(S) + (M + N)

        #partitioning reads and writes both tables, 2(M+N)
        hash_cost = 3(M+N)

        #variables

        M = number_of_pages_in_R
        N = number_of_pages_in_S
        p_R = number_of_R_tuples_in_1_page. #p_R*M is the total number of tuples in R
        B #number of buffer pages, meaning how many pages of memory the join is allowed to use at once

        Index_nested_loop_var

        M # reading R from start to finish
        p_R*M # one index lookup into S for every tuple in R
        lookup_cost #finding the match in the index, about 1.2 I/Os for a hash index, or 2-4 for a B+ tree
                    #fetching the matching S tuples. With clustered index, all matches sit so it's 1 more I/O. Unclustered, costs one I/O for each matching tuple.

        Sort_merge_var

        sort(R) # 2 * M * passes - each pass of the eternal sort reads every page of R and writes it back out
        passes # how many times the sort goes over the data, depends on B. with enough memory sort takes 2 passes which gives 4M
        M + N # Merge phase reads each sorted table once, holds when join keys are mostly unique. If many tuples share the same key, inner side has to be rescanned.
        5(M+N) vs 3(M+N) # 5 is two full sorts plus merge, 3 comes from combining the final sort pass with the merge which avoids writing the sorted output.

        Hash_var

        2(M+N) # partitioning phase, each table is read once and hashed into partitions
        M+N # probing phase. Each pair of matching partitions is read back.

        #Number of pages

        tuple_size # sum of column widths + a per row header
                    #postgres has fixed width columns In Postgres, for example, integer is 4 bytes, bigint 8, boolean 1, date 4, and double precision 8.
                    #Planners use an average width taken from data in terms of bytes. x + 1 for anything up to 126 bytes
                    #The row header is per-row bookkeeping the storage layer adds: visibility info, a null bitmap, and alignment padding. In Postgres it's a 23/24 bytes

        tuples_per_page # page size / tuple size
        total_tuples_in_table # pages * tuples per page
        pages_per_table # number of tuples / tuples per page, Note pages are usually 4 - 8 kb
        """