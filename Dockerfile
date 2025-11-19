# syntax=docker/dockerfile:1
# Lightweight nginx image to serve the static TableTorque site
FROM nginx:1.27-alpine

# Remove the default nginx static assets
RUN rm -rf /usr/share/nginx/html/*

# Copy our custom nginx configuration
COPY docker/default.conf /etc/nginx/conf.d/default.conf

# Copy the static site into the container
COPY src/index.html /usr/share/nginx/html/index.html
COPY src/assets /usr/share/nginx/html/assets

# Expose port 80 for HTTP traffic
EXPOSE 80

# Use the default nginx startup command
CMD ["nginx", "-g", "daemon off;"]
