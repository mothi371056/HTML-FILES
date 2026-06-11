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
            database.delete(id);
            response.sendRedirect("viewuser.jsp");
        %>
    </body>
</html>
