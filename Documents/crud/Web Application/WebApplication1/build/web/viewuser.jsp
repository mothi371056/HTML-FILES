<%-- 
    Document   : viewuser.jsp
    Created on : 17-Jan-2023, 7:21:32 pm
    Author     : munta
--%>

<%@page contentType="text/html" pageEncoding="UTF-8"%>
<!doctype html>
<html lang="en">
  <head>
    <!-- Required meta tags -->
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1, shrink-to-fit=no">
    <link href="https://fonts.googleapis.com/css?family=Roboto:300,400&display=swap" rel="stylesheet">

    <link rel="stylesheet" href="css-table-16/fonts/icomoon/style.css">

    <link rel="stylesheet" href="css-table-16/css/owl.carousel.min.css">

    <!-- Bootstrap CSS -->
    <link rel="stylesheet" href="css-table-16/css/bootstrap.min.css">
    
    <!-- Style -->
    <link rel="stylesheet" href="css-table-16/css/style.css">
    <link rel="stylesheet" href="css-table-16/button.css">

    <title>Table #6</title>
  </head>
  <%@page import="databasestorage.database,java.sql.*"%> 
  <body>
  <div class="content">
    
    <div class="container">
      <h2 class="mb-5">Table #6</h2>
      

      <div class="table-responsive">

        <table class="table table-striped custom-table">
        <%ResultSet resultset = database.display();%>
        <thead>
            <tr>
              
              <th scope="col">Name</th>
              <th scope="col">Department</th>
              <th scope="col">Year</th>
              <th scope="col">Course</th>
              <th scope="col"></th>
            </tr>
          </thead>
      <% while(resultset.next()){ %>
       <tbody>
            <tr scope="row"> 
                      <td><%= resultset.getString(2) %></a></td>
                      <td>
                        <%= resultset.getString(3) %>
                      </td>
                      <td><%= resultset.getInt(4) %></td>
                      <td> <%= resultset.getString(5) %></td>
                      <td><form action ="editform.jsp" method="post">
                              <input name="id" type="hidden" value="<%= resultset.getInt(1)%>">
                              <input name="Name" type="hidden" value="<%= resultset.getString(2)%>">
                              <input name="Department" type="hidden" value="<%= resultset.getString(3)%>">
                              <input name="Year" type="hidden" value="<%= resultset.getInt(4)%>">
                              <input name="Course" type="hidden" value="<%= resultset.getString(5)%>">
                              <input type = 'submit'title = "edit" class="button-29"  value ="Edit">
                          </form></td>
                       <td><form action ="deleteuser.jsp" method="post">
                              <input name="id" type="hidden" value="<%= resultset.getString(1)%>">
                              <input type = 'submit'title = "Delete" class="button-29" value ="Delete">
                          </form></td>
            
            </tr>
      <% } %>
     </tbody>
        </table>
     <center>
        <form action ="add user.jsp"><input type = 'submit' class = "button-29" title = "Add user" value ="Add New User"></form>
     </center>
      </div>


    </div>

  </div>
    
    

    <script src="css-table-16/js/jquery-3.3.1.min.js"></script>
    <script src="css-table-16/js/popper.min.js"></script>
    <script src="css-table-16/js/bootstrap.min.js"></script>
    <script src="css-table-16/js/main.js"></script>
  </body>
</html>
