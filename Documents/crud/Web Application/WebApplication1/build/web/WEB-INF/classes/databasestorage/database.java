package databasestorage;
import java.sql.*;
/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */
/**
 *
 * @author munta
 */
public class database
{
    private static Connection getConnection() throws ClassNotFoundException, SQLException
    {
        Class.forName("com.mysql.cj.jdbc.Driver");
        Connection con=DriverManager.getConnection("jdbc:mysql://localhost:3306/web?autoReconnect=true&useSSL=false","root","1q2w3e4r");
        return con;
    }
    public static int save (String name,String dept,int year,String course) throws ClassNotFoundException, SQLException
    {
        int status = 0;
        try
        {  
            Connection myconn1 = getConnection();
            PreparedStatement ps = myconn1.prepareStatement( "insert into StudentRec(Name,Department,Year,Course) values(?,?,?,?)");
            ps.setString(1,name);  
            ps.setString(2,dept);  
            ps.setInt(3,year);  
            ps.setString(4,course);   
            status=ps.executeUpdate();  
        }
        catch(SQLException e){System.out.println(e);}  
        return status;
    }
    public static int edit (String name,String dept,int year,String course, int id) throws ClassNotFoundException, SQLException
    {
        int status = 0;
        try
        {  
            Connection myconn1 = getConnection();
            PreparedStatement ps = myconn1.prepareStatement( "update studentrec set Name ='"+name+"', Department = '"+dept+"',Year = '"+year+"',Course ='"+course+"' where id ="+id+";");
            status=ps.executeUpdate();  
        }
        catch(SQLException e){System.out.println(e);}  
        return status;
    }
    public static ResultSet display() throws SQLException, ClassNotFoundException
    {
        Connection myconn1 = getConnection();
        Statement statement = myconn1.createStatement() ;
        ResultSet rs = statement.executeQuery("select * from studentrec");
        return rs;
    }
    public static void delete (int id) throws SQLException, ClassNotFoundException
    {
        Connection con = getConnection();
        Statement s1 = con.createStatement();
        s1.executeUpdate("DELETE FROM studentrec WHERE ID="+id+";");
    }
}
