<%-- 
    Document   : deleteuser.jsp
    Created on : 17-Jan-2023, 11:28:13 pm
    Author     : munta
--%>

<%@page contentType="text/html" pageEncoding="UTF-8"%>
<!DOCTYPE html>
<html>
    <head>
        <meta http-equiv="Content-Type" content="text/html; charset=UTF-8">
        <title>JSP Page</title>
    </head>
     <%@page import="databasestorage.database,java.sql.*"%> 
    <body>
        <% 
            int id = Integer.parseInt(request.getParameter("id"));
            String name = request.getParameter("Name");
            String dept = request.getParameter("Department");
            int year = Integer.parseInt(request.getParameter("Year"));
            String course = request.getParameter("Course");
            database.edit(name,dept,year,course,id);
            response.sendRedirect("viewuser.jsp");
        %>
    </body>
</html>
