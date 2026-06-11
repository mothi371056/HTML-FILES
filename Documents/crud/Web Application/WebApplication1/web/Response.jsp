<%-- 
    Document   : Response
    Created on : 02-Jan-2023, 8:46:05 am
    Author     : munta
--%>
<%@page contentType="text/html" pageEncoding="UTF-8"%>
<!DOCTYPE html>
<html>
    <head>
        <meta http-equiv="Content-Type" content="text/html; charset=UTF-8">
        <title>Page</title>
    </head>
    <%@page import="databasestorage.database"%> 
    <body>
        <%
           //out.print(request.getParameter("Name"));
           String name = request.getParameter("Name");
           String dept = request.getParameter("Department");
           int year = Integer.parseInt(request.getParameter("Year"));
           String course = request.getParameter("Course");
           if(database.save(name,dept,year,course)==1)out.println("Values are added to the database");
           response.sendRedirect("viewuser.jsp");
        %>
        
        
    </body>
</html>
