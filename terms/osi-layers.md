---
term: OSI layers
slug: osi-layers
manual_locked: false
summary: 'Per SANS, the main idea in OSI is that the process of communication between
  two end points in a telecommunication network can be divided into layers, with each
  layer adding its own set of special, related functions. Each communicating user
  or program is at a computer equipped with these seven layers of function. So, in
  a given message between users, there will be a flow of data through each layer at
  one end down through the layers in that computer and, at the other end, when the
  message arrives, another flow of data up through the layers in the receiving computer
  and ultimately to the end user or program. The actual programming and hardware that
  furnishes these seven layers of function is usually a combination of the computer
  operating system, applications (such as your Web browser), TCP/IP or alternative
  transport and network protocols, and the software and hardware that enable you to
  put a signal on one of the lines attached to your computer. OSI divides telecommunication
  into seven layers. The layers are in two groups. The upper four layers are used
  whenever a message passes from or to a user. The lower three layers (up to the network
  layer) are used when any message passes through the host computer or router. Messages
  intended for this computer pass to the upper layers. Messages destined for some
  other host are not passed up to the upper layers but are forwarded to another host.
  The seven layers are: Layer 7: The application layer...This is the layer at which
  communication partners are identified, quality of service is identified, user authentication
  and privacy are considered, and any constraints on data syntax are identified. (This
  layer is not the application itself, although some applications may perform application
  layer functions.) Layer 6: The presentation layer...This is a layer, usually part
  of an operating system, that converts incoming and outgoing data from one presentation
  format to another (for example, from a text stream into a popup window with the
  newly arrived text). Sometimes called the syntax layer. Layer 5: The session layer...This
  layer sets up, coordinates, and terminates conversations, exchanges, and dialogs
  between the applications at each end. It deals with session and connection coordination.
  Layer 4: The transport layer...This layer manages the end-to-end control (for example,
  determining whether all packets have arrived) and error-checking. It ensures complete
  data transfer. Layer 3: The network layer...This layer handles the routing of the
  data (sending it in the right direction to the right destination on outgoing transmissions
  and receiving incoming transmissions at the packet level). The network layer does
  routing and forwarding. Layer 2: The data-link layer...This layer provides synchronization
  for the physical level and does bit-stuffing for strings of 1''s in excess of 5.
  It furnishes transmission protocol knowledge and management. Layer 1: The physical
  layer...This layer conveys the bit stream through the network at the electrical
  and mechanical level. It provides the hardware means of sending and receiving data
  on a carrier.'
aliases: []
related_terms:
- process
- network
- computer
- communicate-p-function
- message
- end-user
- hardware
- backup
review_status: sourced_draft
review_reasons: []
sources:
- name: SANS
  ref: SANS Glossary
  url: https://www.sans.org/security-resources/glossary-of-terms
---

## Summary
Per SANS, the main idea in OSI is that the process of communication between two end points in a telecommunication network can be divided into layers, with each layer adding its own set of special, related functions. Each communicating user or program is at a computer equipped with these seven layers of function. So, in a given message between users, there will be a flow of data through each layer at one end down through the layers in that computer and, at the other end, when the message arrives, another flow of data up through the layers in the receiving computer and ultimately to the end user or program. The actual programming and hardware that furnishes these seven layers of function is usually a combination of the computer operating system, applications (such as your Web browser), TCP/IP or alternative transport and network protocols, and the software and hardware that enable you to put a signal on one of the lines attached to your computer. OSI divides telecommunication into seven layers. The layers are in two groups. The upper four layers are used whenever a message passes from or to a user. The lower three layers (up to the network layer) are used when any message passes through the host computer or router. Messages intended for this computer pass to the upper layers. Messages destined for some other host are not passed up to the upper layers but are forwarded to another host. The seven layers are: Layer 7: The application layer...This is the layer at which communication partners are identified, quality of service is identified, user authentication and privacy are considered, and any constraints on data syntax are identified. (This layer is not the application itself, although some applications may perform application layer functions.) Layer 6: The presentation layer...This is a layer, usually part of an operating system, that converts incoming and outgoing data from one presentation format to another (for example, from a text stream into a popup window with the newly arrived text). Sometimes called the syntax layer. Layer 5: The session layer...This layer sets up, coordinates, and terminates conversations, exchanges, and dialogs between the applications at each end. It deals with session and connection coordination. Layer 4: The transport layer...This layer manages the end-to-end control (for example, determining whether all packets have arrived) and error-checking. It ensures complete data transfer. Layer 3: The network layer...This layer handles the routing of the data (sending it in the right direction to the right destination on outgoing transmissions and receiving incoming transmissions at the packet level). The network layer does routing and forwarding. Layer 2: The data-link layer...This layer provides synchronization for the physical level and does bit-stuffing for strings of 1's in excess of 5. It furnishes transmission protocol knowledge and management. Layer 1: The physical layer...This layer conveys the bit stream through the network at the electrical and mechanical level. It provides the hardware means of sending and receiving data on a carrier.

## Authoritative Sources
### SANS — SANS Glossary
> "The main idea in OSI is that the process of communication between two end points in a telecommunication network can be divided into layers, with each layer adding its own set of special, related functions. Each communicating user or program is at a computer equipped with these seven layers of function. So, in a given message between users, there will be a flow of data through each layer at one end down through the layers in that computer and, at the other end, when the message arrives, another flow of data up through the layers in the receiving computer and ultimately to the end user or program. The actual programming and hardware that furnishes these seven layers of function is usually a combination of the computer operating system, applications (such as your Web browser), TCP/IP or alternative transport and network protocols, and the software and hardware that enable you to put a signal on one of the lines attached to your computer. OSI divides telecommunication into seven layers. The layers are in two groups. The upper four layers are used whenever a message passes from or to a user. The lower three layers (up to the network layer) are used when any message passes through the host computer or router. Messages intended for this computer pass to the upper layers. Messages destined for some other host are not passed up to the upper layers but are forwarded to another host. The seven layers are: Layer 7: The application layer...This is the layer at which communication partners are identified, quality of service is identified, user authentication and privacy are considered, and any constraints on data syntax are identified. (This layer is not the application itself, although some applications may perform application layer functions.) Layer 6: The presentation layer...This is a layer, usually part of an operating system, that converts incoming and outgoing data from one presentation format to another (for example, from a text stream into a popup window with the newly arrived text). Sometimes called the syntax layer. Layer 5: The session layer...This layer sets up, coordinates, and terminates conversations, exchanges, and dialogs between the applications at each end. It deals with session and connection coordination. Layer 4: The transport layer...This layer manages the end-to-end control (for example, determining whether all packets have arrived) and error-checking. It ensures complete data transfer. Layer 3: The network layer...This layer handles the routing of the data (sending it in the right direction to the right destination on outgoing transmissions and receiving incoming transmissions at the packet level). The network layer does routing and forwarding. Layer 2: The data-link layer...This layer provides synchronization for the physical level and does bit-stuffing for strings of 1's in excess of 5. It furnishes transmission protocol knowledge and management. Layer 1: The physical layer...This layer conveys the bit stream through the network at the electrical and mechanical level. It provides the hardware means of sending and receiving data on a carrier."
> Link: https://www.sans.org/security-resources/glossary-of-terms

## Related Terms
- [process](process.md)
- [network](network.md)
- [computer](computer.md)
- [communicate-p-function](communicate-p-function.md)
- [message](message.md)
- [end-user](end-user.md)
- [hardware](hardware.md)
- [backup](backup.md)
