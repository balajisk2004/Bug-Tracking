import pymysql

# This tricks Django into thinking you have a newer mysqlclient version
pymysql.version_info = (2, 2, 1, "final", 0) 
pymysql.install_as_MySQLdb()
